"""System backup/restore coverage for MCP client credentials and audit."""
from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
import zipfile

from tests.test_support import TEST_DATA_DIR  # noqa: F401
from ospy import i18n  # noqa: F401
from ospy import backup


class MCPSystemBackupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.path = self.root / 'ospy/data/mcp/mcp.sqlite3'
        self.path.parent.mkdir(parents=True)
        with closing(sqlite3.connect(self.path)) as db:
            db.executescript('''
                CREATE TABLE clients(id TEXT PRIMARY KEY, name TEXT, token TEXT, permissions TEXT, enabled INTEGER);
                CREATE TABLE audit(id INTEGER PRIMARY KEY, time REAL, client TEXT, tool TEXT, outcome TEXT);
            ''')
            db.execute('INSERT INTO clients VALUES(?,?,?,?,?)',
                       ('client1', 'Test client', 'test-only-token-never-production', '["read","control"]', 1))
            db.execute('INSERT INTO audit VALUES(?,?,?,?,?)', (1, 123, 'client1', 'ospy__status', 'ok'))
            db.commit()

    def tearDown(self):
        self.tmp.cleanup()

    def test_system_backup_restores_clients_permissions_and_audit(self):
        archive = backup.create_system_backup(root=self.root)
        manifest = backup.inspect_backup(archive)
        self.assertTrue(manifest['mcp']['included'])
        self.assertTrue(manifest['mcp']['contains_credentials'])
        target = self.root / 'restored'
        staging, _ = backup.stage_restore(archive, root=target)
        backup.apply_staged_restore(staging, root=target)
        restored = target / 'ospy/data/mcp/mcp.sqlite3'
        with closing(sqlite3.connect(restored)) as db:
            self.assertEqual(db.execute('PRAGMA integrity_check').fetchone(), ('ok',))
            self.assertEqual(db.execute('SELECT name,token,permissions,enabled FROM clients').fetchone(),
                ('Test client', 'test-only-token-never-production', '["read","control"]', 1))
            self.assertEqual(db.execute('SELECT client,tool,outcome FROM audit').fetchone(),
                ('client1', 'ospy__status', 'ok'))

    def test_wal_snapshot_keeps_committed_rows_and_excludes_sidecars(self):
        connection = sqlite3.connect(self.path)
        try:
            connection.execute('PRAGMA journal_mode=WAL')
            connection.execute('UPDATE clients SET enabled=0 WHERE id=?', ('client1',))
            connection.commit()
            self.assertTrue(Path(str(self.path) + '-wal').exists())
            archive = backup.create_system_backup(root=self.root)
            with zipfile.ZipFile(archive) as z:
                self.assertIn('ospy/data/mcp/mcp.sqlite3', z.namelist())
                self.assertFalse(any(n.endswith(('-wal', '-shm', '-journal')) for n in z.namelist()))
            staging, _ = backup.stage_restore(archive, root=self.root / 'wal-restore')
            with closing(sqlite3.connect(Path(staging) / 'ospy/data/mcp/mcp.sqlite3')) as restored:
                self.assertEqual(restored.execute('SELECT enabled FROM clients').fetchone(), (0,))
        finally:
            connection.close()

    def test_corrupt_mcp_database_prevents_a_misleading_successful_backup(self):
        self.path.write_bytes(b'not a SQLite database')
        with self.assertRaises(backup.BackupError):
            backup.create_system_backup(root=self.root)
        self.assertEqual(list((self.root / 'ospy/backup').glob('*.zip')), [])

    def test_restore_rejects_mcp_metadata_with_another_path(self):
        archive = backup.create_system_backup(root=self.root)
        altered = self.root / 'invalid-metadata.zip'
        with zipfile.ZipFile(archive) as source, zipfile.ZipFile(altered, 'w') as destination:
            for name in source.namelist():
                data = source.read(name)
                if name == backup.MANIFEST_NAME:
                    manifest = json.loads(data)
                    manifest['mcp']['path'] = 'ospy/data/unexpected.sqlite3'
                    data = json.dumps(manifest).encode('utf-8')
                destination.writestr(name, data)
        with self.assertRaises(backup.BackupError):
            backup.stage_restore(altered, root=self.root / 'bad-restore')


if __name__ == '__main__':
    unittest.main()
