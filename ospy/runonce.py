#!/usr/bin/env python
# -*- coding: utf-8 -*-
__author__ = u'Rimco'

import datetime
from threading import RLock


class _RunOnceProgram(object):
    def __init__(self):
        self.name = _('Run-Once')
        self._lock = RLock()
        self._start = datetime.datetime.now()
        self._station_seconds = {}
        self.respect_safety = False

    def clear(self):
        with self._lock:
            for station in self._station_seconds:
                self._station_seconds[station] = 0

    def cancel(self, station):
        """Cancel a pending station request without restarting other stations."""
        with self._lock:
            self._station_seconds[station] = 0

    def set(self, station_seconds, respect_safety=False):
        """Map station indices to seconds; opt in to scheduler and rain blocks.

        Existing callers retain the legacy manual Run-Once behavior. Safety-
        aware callers use the scheduler's normal automatic-run conditions.
        """
        if not isinstance(respect_safety, bool):
            raise ValueError('respect_safety must be a boolean')
        with self._lock:
            self.respect_safety = respect_safety
            self._start = datetime.datetime.now()
            self._station_seconds = station_seconds.copy()

    def is_active(self, date_time, station):
        with self._lock:
            seconds = (date_time - self._start).total_seconds()
            return self._station_seconds.get(station, 0) > seconds >= 0

    def active_intervals(self, date_time_start, date_time_end, station):
        result = []
        with self._lock:
            if station in self._station_seconds and self._station_seconds[station] > 0:
                station_start = self._start
                station_end = self._start + datetime.timedelta(seconds=self._station_seconds[station])
                if station_end > date_time_start and station_start < date_time_end:
                    result.append({
                        'start': station_start,
                        'end': station_end,
                        'manual': not self.respect_safety,
                    })
        return result


run_once = _RunOnceProgram()
