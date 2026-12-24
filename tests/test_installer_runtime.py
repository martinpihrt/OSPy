"""Execute real installer Bash functions with isolated OS command substitutes."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys
import types
from unittest.mock import patch
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallerRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        candidate = Path(os.environ.get('ProgramFiles', r'C:\Program Files')) / 'Git/bin/bash.exe'
        cls.bash = str(candidate) if os.name == 'nt' and candidate.exists() else shutil.which('bash')
        if not cls.bash:
            raise unittest.SkipTest('Bash required for isolated installer execution')
        cls.source = (ROOT / 'ospy_setup.sh').read_text(encoding='utf-8')
        cls.functions = cls.source.split('# BEGIN OSPY RUNTIME FUNCTIONS\n')[1].split('# END OSPY RUNTIME FUNCTIONS')[0]

    def run_scenario(self, scenario):
        # Replace a literal only in the test copy; production has no root override.
        functions = self.functions.replace('local service_root="/etc/systemd/system"', 'local service_root="$test_root/systemd"')
        harness = r'''
set -Eeuo pipefail
test_root="$(mktemp -d)"
trap 'rm -rf -- "$test_root"' EXIT
mkdir -p "$test_root/systemd/ospy.service.d" "$test_root/OSPy/service" "$test_root/OSPy/ospy"
target="$test_root/OSPy"
python_path="$target/.venv/bin/python"
printf 'WorkingDirectory=%s\nEnvironment=KEEP_ME=1\n' "$target" > "$test_root/systemd/ospy.service"
printf 'WorkingDirectory={{OSPY_DIR}}\nExecStart={{PYTHON}} -u {{OSPY_DIR}}/run.py\n' > "$target/service/ospy.service"
printf 'settings survive' > "$target/ospy/options.marker"
printf '[Service]\nEnvironment=UNRELATED=1\n' > "$test_root/systemd/ospy.service.d/10-unrelated.conf"
printf 'previous runtime' > "$test_root/systemd/ospy.service.d/90-ospy-python.conf"
printf running > "$test_root/state"
mode=success
existing=true
systemctl() {
  printf '%s\n' "$*" >> "$test_root/commands"
  case "$1" in
    show)
      case "$2" in
        --property=FragmentPath) if [ "$existing" = true ]; then printf '%s/ospy.service\n' "$test_root/systemd"; fi ;;
        --property=WorkingDirectory) if [ "$mode" = wrong-directory ]; then printf '/another/OSPy\n'; else printf '%s/OSPy\n' "$test_root"; fi ;;
        --property=ExecStart) if [ "$mode" = overridden ]; then printf "{ path=/usr/bin/python3 ; }"; else printf "{ path=%s ; }\n" "$python_path"; fi ;;
        --property=User) if [ "$mode" = custom-user ]; then printf another-user; fi ;;
        --property=MainPID) if [ "$mode" = restarting ] && [ -f "$test_root/pid-read" ]; then printf '456\n'; else touch "$test_root/pid-read"; printf '123\n'; fi ;;
      esac ;;
    is-active) [ "$(cat "$test_root/state")" = running ] ;;
    restart)
      if [ "$mode" = restart-fail ]; then printf stopped > "$test_root/state"; return 1; fi
      printf running > "$test_root/state"
      if [ "$mode" = crashing ]; then printf stopped > "$test_root/state"; fi ;;
    stop) printf stopped > "$test_root/state" ;;
    start) printf running > "$test_root/state" ;;
    *) return 0 ;;
  esac
}
sleep() { :; }
journalctl() { printf 'simulated startup log\n'; }
whiptail() { [ "$mode" != cancelled ]; }
apt-get() { printf 'apt %s\n' "$*" >> "$test_root/commands"; }
python3() {
  printf 'python3 %s\n' "$*" >> "$test_root/commands"
  [ "$mode" != venv-fail ] || return 1
  mkdir -p "$target/.venv/bin"
  cat > "$target/.venv/bin/python" <<'FAKE'
#!/bin/bash
if [ "$1" = - ]; then cat >/dev/null; fi
exit 0
FAKE
  chmod +x "$target/.venv/bin/python"
}
'''
        with tempfile.TemporaryDirectory() as directory:
            script = Path(directory) / 'scenario.sh'
            script.write_text(harness + '\n' + functions + '\n' + scenario, encoding='utf-8', newline='\n')
            result = subprocess.run([self.bash, str(script)], text=True, capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + '\n' + result.stderr)
        return result

    def run_runtime_probe(self, prefix='virtual', version=(3, 11, 2), missing=None):
        probe = self.source.split("<<'PY_RUNTIME'\n", 1)[1].split('\nPY_RUNTIME', 1)[0]
        modules = {name: types.ModuleType(name) for name in ('cmarkgfm', 'holidays', 'PIL', 'qrcode', 'requests')}
        if missing:
            modules[missing] = None
        with patch.dict(sys.modules, modules), patch.object(sys, 'prefix', prefix), patch.object(sys, 'version_info', version):
            exec(compile(probe, 'installer-runtime-probe', 'exec'), {})

    def test_runtime_probe_accepts_supported_virtual_python_and_real_sqlite(self):
        self.run_runtime_probe()

    def test_runtime_probe_rejects_old_python(self):
        with self.assertRaisesRegex(SystemExit, '3.11.2'):
            self.run_runtime_probe(version=(3, 11, 1))

    def test_runtime_probe_rejects_system_interpreter(self):
        with self.assertRaisesRegex(SystemExit, 'not a virtual environment'):
            self.run_runtime_probe(prefix=sys.base_prefix)

    def test_runtime_probe_rejects_missing_core_dependency(self):
        with self.assertRaises(ModuleNotFoundError):
            self.run_runtime_probe(missing='requests')

    def test_complete_installer_bash_syntax(self):
        result = subprocess.run([self.bash, '-n', str(ROOT / 'ospy_setup.sh')], capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_existing_service_preserves_custom_configuration_and_reuses_runtime(self):
        self.run_scenario(r'''
prepare_ospy_runtime "$target"
install_ospy_runtime_service "$target"
grep -Fq 'Environment=KEEP_ME=1' "$test_root/systemd/ospy.service"
grep -Fq 'Environment=UNRELATED=1' "$test_root/systemd/ospy.service.d/10-unrelated.conf"
grep -Fq "ExecStart=$python_path -u $target/run.py" "$test_root/systemd/ospy.service.d/90-ospy-python.conf"
grep -Fq 'python3 -m venv --system-site-packages' "$test_root/commands"
! grep -q '^enable ' "$test_root/commands"
[ "$(cat "$target/ospy/options.marker")" = 'settings survive' ]
install_ospy_runtime_service "$target"
''')

    def test_fresh_service_is_rendered_and_enabled(self):
        self.run_scenario(r'''
existing=false
rm "$test_root/systemd/ospy.service" "$test_root/systemd/ospy.service.d/90-ospy-python.conf"
printf stopped > "$test_root/state"
prepare_ospy_runtime "$target"
install_ospy_runtime_service "$target"
grep -Fq "WorkingDirectory=$target" "$test_root/systemd/ospy.service"
grep -Fq "ExecStart=$python_path -u $target/run.py" "$test_root/systemd/ospy.service"
grep -q '^enable ospy.service' "$test_root/commands"
''')

    def check_rollback(self, mode, active=True):
        # Do not call the real function in an if/! condition, which disables
        # Bash errexit inside functions. A subshell contains the expected error.
        scenario = r'''
prepare_ospy_runtime "$target"
mode=MODE
INITIAL
set +e
( set -e; install_ospy_runtime_service "$target" )
result=$?
set -e
[ "$result" != 0 ]
[ "$(cat "$test_root/systemd/ospy.service.d/90-ospy-python.conf")" = 'previous runtime' ]
grep -Fq 'Environment=KEEP_ME=1' "$test_root/systemd/ospy.service"
grep -Fq 'Environment=UNRELATED=1' "$test_root/systemd/ospy.service.d/10-unrelated.conf"
[ "$(cat "$target/ospy/options.marker")" = 'settings survive' ]
[ "$(cat "$test_root/state")" = STATE ]
'''.replace('MODE', mode).replace('INITIAL', '' if active else 'printf stopped > "$test_root/state"').replace('STATE', 'running' if active else 'stopped')
        result = self.run_scenario(scenario)
        self.assertIn('Previous OSPy service configuration and running/stopped state restored.', result.stderr)

    def test_failed_restart_restores_previous_active_service(self):
        self.check_rollback('restart-fail')

    def test_crashing_service_restores_previous_configuration(self):
        self.check_rollback('crashing')

    def test_restart_loop_is_rejected(self):
        self.check_rollback('restarting')

    def test_failed_migration_keeps_previously_stopped_service_stopped(self):
        self.check_rollback('restart-fail', active=False)

    def test_failed_fresh_start_removes_only_created_service_files(self):
        self.run_scenario(r'''
existing=false
mode=restart-fail
rm "$test_root/systemd/ospy.service" "$test_root/systemd/ospy.service.d/90-ospy-python.conf"
printf stopped > "$test_root/state"
set +e
( set -e; install_ospy_runtime_service "$target" )
result=$?
set -e
[ "$result" != 0 ]
[ ! -e "$test_root/systemd/ospy.service" ]
[ ! -e "$test_root/systemd/ospy.service.d/90-ospy-python.conf" ]
[ -f "$test_root/systemd/ospy.service.d/10-unrelated.conf" ]
grep -q '^disable ospy.service' "$test_root/commands"
''')

    def test_other_installation_is_not_modified(self):
        self.run_scenario(r'''
mode=wrong-directory
set +e
( set -e; install_ospy_runtime_service "$target" )
result=$?
set -e
[ "$result" != 0 ]
[ "$(cat "$test_root/systemd/ospy.service.d/90-ospy-python.conf")" = 'previous runtime' ]
! grep -Eq '^(stop|restart|daemon-reload) ' "$test_root/commands"
''')

    def test_preparation_failure_never_changes_service(self):
        self.run_scenario(r'''
mode=venv-fail
set +e
( set -e; prepare_ospy_runtime "$target"; install_ospy_runtime_service "$target" )
result=$?
set -e
[ "$result" != 0 ]
[ "$(cat "$test_root/systemd/ospy.service.d/90-ospy-python.conf")" = 'previous runtime' ]
! grep -q 'restart ospy.service' "$test_root/commands"
''')

    def test_runtime_menu_migrates_existing_service_without_other_setup_steps(self):
        self.run_scenario(r'''
touch "$target/run.py"
migrate_existing_ospy_runtime
grep -q '^apt install -y python3-venv' "$test_root/commands"
grep -Fq "ExecStart=$python_path -u $target/run.py" "$test_root/systemd/ospy.service.d/90-ospy-python.conf"
''')

    def test_custom_service_user_is_not_silently_replaced(self):
        self.run_scenario(r'''
mode=custom-user
set +e
( set -e; install_ospy_runtime_service "$target" )
result=$?
set -e
[ "$result" != 0 ]
[ "$(cat "$test_root/systemd/ospy.service.d/90-ospy-python.conf")" = 'previous runtime' ]
! grep -q '^restart ' "$test_root/commands"
''')

    def test_later_dropin_cannot_silently_override_the_selected_interpreter(self):
        self.check_rollback('overridden')

    def test_cancelled_migration_does_not_install_packages_or_restart(self):
        self.run_scenario(r'''
touch "$target/run.py"
mode=cancelled
migrate_existing_ospy_runtime
! grep -Eq '^(apt|restart|python3) ' "$test_root/commands"
''')


if __name__ == '__main__':
    unittest.main()
