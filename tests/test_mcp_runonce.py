"""Safety-aware Run-Once regression tests against the native scheduler."""
import datetime
import unittest
from unittest.mock import patch

from tests.test_support import TEST_DATA_DIR  # noqa: F401
from ospy.options import options
from ospy.runonce import run_once
from ospy.scheduler import predicted_schedule
from ospy.stations import stations
from ospy.log import log


class SafetyRunOnceTests(unittest.TestCase):
    def setUp(self):
        self.original = {key: getattr(options, key) for key in (
            'scheduler_enabled', 'manual_mode', 'output_count', 'rain_block', 'max_usage')}
        options.output_count = max(8, options.output_count)
        options.manual_mode = False
        options.scheduler_enabled = True
        options.max_usage = 0
        self.station = next(s for s in stations.get() if not s.is_master and not s.is_master_two and not s.is_master_by_program)
        self.old_enabled = self.station.enabled
        self.old_ignore = self.station.ignore_rain
        self.station.enabled = True
        self.station.ignore_rain = False
        run_once.clear()

    def tearDown(self):
        run_once.clear()
        self.station.enabled = self.old_enabled
        self.station.ignore_rain = self.old_ignore
        for key, value in self.original.items():
            setattr(options, key, value)

    def intervals(self):
        now = datetime.datetime.now()
        with patch.object(log, 'finished_runs', return_value=[]), patch.object(log, 'active_runs', return_value=[]):
            return [e for e in predicted_schedule(now - datetime.timedelta(seconds=1),
                now + datetime.timedelta(hours=1)) if e['station'] == self.station.index and e['program'] == -1]

    def test_safe_request_obeys_disabled_scheduler_and_default_is_compatible(self):
        options.scheduler_enabled = False
        run_once.set({self.station.index: 30}, respect_safety=True)
        entries = self.intervals()
        self.assertTrue(entries)
        self.assertFalse(entries[0]['manual'])
        self.assertEqual(entries[0]['blocked'], 'disabled scheduler')
        run_once.set({self.station.index: 30})
        self.assertTrue(self.intervals()[0]['manual'])

    def test_safe_request_obeys_rain_delay(self):
        options.rain_block = datetime.datetime.now() + datetime.timedelta(hours=1)
        run_once.set({self.station.index: 30}, respect_safety=True)
        # A future interval exercises predicted_schedule's start-time rain test.
        run_once._start += datetime.timedelta(seconds=1)
        self.assertEqual(self.intervals()[0]['blocked'], 'rain delay')

    def test_cancel_does_not_restart_other_station_or_extend_duration(self):
        run_once.set({self.station.index: 30, 999: 40}, respect_safety=True)
        start = run_once._start
        run_once.cancel(self.station.index)
        self.assertEqual(run_once._start, start)
        self.assertEqual(run_once._station_seconds[999], 40)
        self.assertFalse(run_once.is_active(datetime.datetime.now(), self.station.index))
        with self.assertRaises(ValueError):
            run_once.set({0: 10}, respect_safety='yes')


if __name__ == '__main__':
    unittest.main()
