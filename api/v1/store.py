"""Persistent security and mobile-client state for API v1."""

import hashlib
import datetime
import json
import os
import secrets
import sqlite3
import threading
import time
import uuid

import web


SCHEMA_VERSION = 6
DEFAULT_REFRESH_LIFETIME = 30 * 24 * 60 * 60
DEFAULT_MOBILE_DIAGNOSTIC_LIMIT = 1000
MIN_MOBILE_DIAGNOSTIC_LIMIT = 1
MAX_MOBILE_DIAGNOSTIC_LIMIT = 100000
# Existing rotations created before the acknowledgement migration keep their
# original short recovery window. New rotations remain recoverable until their
# predecessor expires, but only until the replacement is actually used.
REFRESH_RECOVERY_GRACE = 5 * 60
DEFAULT_PUSH_RELAY_URL = (
    "https://ospy-push-relay-668635864569.europe-west1.run.app"
)
MAX_NOTIFICATIONS = 1000
MAX_OPERATIONS = 500
PUSH_CATEGORIES = (
    "station_started", "station_stopped", "rain", "diagnostics",
    "updates", "automation", "other",
)


class _ClosingConnection(sqlite3.Connection):
    """Commit or roll back like sqlite3.Connection, then release the file."""

    def __exit__(self, exc_type, exc_value, traceback):
        try:
            return super(_ClosingConnection, self).__exit__(
                exc_type, exc_value, traceback
            )
        finally:
            self.close()


def _data_dir():
    return os.path.abspath(os.environ.get("OSPY_DATA_DIR", os.path.join("ospy", "data")))


def _token_hash(value):
    return hashlib.sha256(str(value).encode("utf-8")).hexdigest()


def _iso_timestamp(value):
    if value is None:
        return None
    return datetime.datetime.fromtimestamp(
        float(value), datetime.timezone.utc
    ).isoformat()


class MobileStore(object):
    """Small SQLite store kept separate from authoritative OSPy settings."""

    def __init__(self):
        self._lock = threading.RLock()
        self._initialized = set()

    @property
    def path(self):
        return os.path.join(_data_dir(), "api_v1.sqlite3")

    def _connect(self):
        path = self.path
        parent = os.path.dirname(path)
        if parent and not os.path.isdir(parent):
            os.makedirs(parent)
        connection = sqlite3.connect(
            path, timeout=10, factory=_ClosingConnection
        )
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys=ON")
        connection.execute("PRAGMA busy_timeout=10000")
        self._initialize(connection, path)
        return connection

    def _initialize(self, connection, path):
        with self._lock:
            if path in self._initialized:
                return
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS devices (
                    id TEXT PRIMARY KEY,
                    username TEXT NOT NULL,
                    role TEXT NOT NULL,
                    name TEXT NOT NULL,
                    app_version TEXT NOT NULL DEFAULT '',
                    created REAL NOT NULL,
                    last_seen REAL NOT NULL,
                    revoked REAL
                );
                CREATE TABLE IF NOT EXISTS refresh_tokens (
                    id TEXT PRIMARY KEY,
                    device_id TEXT NOT NULL REFERENCES devices(id) ON DELETE CASCADE,
                    token_hash TEXT NOT NULL UNIQUE,
                    scopes TEXT NOT NULL,
                    created REAL NOT NULL,
                    expires REAL NOT NULL,
                    last_used REAL NOT NULL,
                    revoked REAL,
                    replaced_by TEXT,
                    recovery_state INTEGER NOT NULL DEFAULT 0
                );
                CREATE INDEX IF NOT EXISTS refresh_tokens_replaced_by
                    ON refresh_tokens(replaced_by);
                CREATE TABLE IF NOT EXISTS login_challenges (
                    id TEXT PRIMARY KEY,
                    username TEXT NOT NULL,
                    nonce TEXT NOT NULL,
                    code_hash TEXT NOT NULL,
                    expires REAL NOT NULL,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    created REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS restore_challenges (
                    id TEXT PRIMARY KEY,
                    purpose TEXT NOT NULL,
                    username TEXT NOT NULL,
                    device_id TEXT NOT NULL,
                    challenge BLOB NOT NULL,
                    expires REAL NOT NULL,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    created REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS restore_credentials (
                    credential_id BLOB PRIMARY KEY,
                    username TEXT NOT NULL,
                    role TEXT NOT NULL,
                    scopes TEXT NOT NULL,
                    device_id TEXT NOT NULL,
                    public_key BLOB NOT NULL,
                    sign_count INTEGER NOT NULL DEFAULT 0,
                    origin TEXT NOT NULL,
                    created REAL NOT NULL,
                    last_used REAL NOT NULL,
                    revoked REAL
                );
                CREATE INDEX IF NOT EXISTS restore_credentials_username
                    ON restore_credentials(username, revoked);
                CREATE TABLE IF NOT EXISTS notifications (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    code TEXT NOT NULL,
                    title TEXT NOT NULL,
                    message TEXT NOT NULL,
                    data TEXT NOT NULL,
                    created REAL NOT NULL,
                    acknowledged REAL
                );
                CREATE TABLE IF NOT EXISTS operations (
                    id TEXT PRIMARY KEY,
                    kind TEXT NOT NULL,
                    status TEXT NOT NULL,
                    progress INTEGER NOT NULL DEFAULT 0,
                    result TEXT NOT NULL DEFAULT '{}',
                    error TEXT NOT NULL DEFAULT '',
                    created REAL NOT NULL,
                    updated REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS push_subscriptions (
                    device_id TEXT PRIMARY KEY REFERENCES devices(id) ON DELETE CASCADE,
                    subscription_id TEXT NOT NULL UNIQUE,
                    send_secret TEXT NOT NULL,
                    enabled INTEGER NOT NULL DEFAULT 1,
                    categories TEXT NOT NULL,
                    registered REAL NOT NULL,
                    updated REAL NOT NULL,
                    last_success REAL,
                    last_failure REAL,
                    failure_reason TEXT NOT NULL DEFAULT ''
                );
                CREATE INDEX IF NOT EXISTS push_subscriptions_enabled
                    ON push_subscriptions(enabled);
                CREATE TABLE IF NOT EXISTS mobile_diagnostics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    device_id TEXT NOT NULL DEFAULT '',
                    device_name TEXT NOT NULL DEFAULT '',
                    username TEXT NOT NULL DEFAULT '',
                    severity TEXT NOT NULL,
                    code TEXT NOT NULL,
                    message TEXT NOT NULL,
                    request_id TEXT NOT NULL DEFAULT '',
                    created REAL NOT NULL
                );
                CREATE INDEX IF NOT EXISTS mobile_diagnostics_created
                    ON mobile_diagnostics(created DESC);
                CREATE INDEX IF NOT EXISTS mobile_diagnostics_device
                    ON mobile_diagnostics(device_id, created DESC);
                CREATE INDEX IF NOT EXISTS mobile_diagnostics_username
                    ON mobile_diagnostics(username, created DESC);
                """
            )
            connection.execute("BEGIN IMMEDIATE")
            token_columns = connection.execute("PRAGMA table_info(refresh_tokens)")
            if not any(row["name"] == "recovery_state" for row in token_columns):
                connection.execute(
                    "ALTER TABLE refresh_tokens ADD COLUMN recovery_state INTEGER NOT NULL DEFAULT 0"
                )
            columns = connection.execute("PRAGMA table_info(mobile_diagnostics)")
            if not any(row["name"] == "request_id" for row in columns):
                connection.execute(
                    "ALTER TABLE mobile_diagnostics ADD COLUMN request_id TEXT NOT NULL DEFAULT ''"
                )
            connection.execute(
                "INSERT OR REPLACE INTO meta(key, value) VALUES('schema_version', ?)",
                (str(SCHEMA_VERSION),),
            )
            connection.commit()
            try:
                os.chmod(path, 0o600)
            except OSError:
                pass
            self._initialized.add(path)

    def meta(self, key, factory=None):
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT value FROM meta WHERE key=?", (key,)
            ).fetchone()
            if row is not None:
                return row["value"]
            if factory is None:
                return None
            value = str(factory())
            connection.execute(
                "INSERT INTO meta(key, value) VALUES(?, ?)", (key, value)
            )
            return value

    def set_meta(self, key, value):
        with self._lock, self._connect() as connection:
            connection.execute(
                """
                INSERT INTO meta(key, value) VALUES(?, ?)
                ON CONFLICT(key) DO UPDATE SET value=excluded.value
                """,
                (str(key), str(value)),
            )

    def push_config(self):
        relay_url = self.meta(
            "push_relay_url", lambda: DEFAULT_PUSH_RELAY_URL
        ).strip()
        return {
            "enabled": self.meta("push_enabled", lambda: "0") == "1",
            "relay_url": relay_url or DEFAULT_PUSH_RELAY_URL,
        }

    def set_push_config(self, enabled, relay_url):
        with self._lock, self._connect() as connection:
            connection.executemany(
                """
                INSERT INTO meta(key, value) VALUES(?, ?)
                ON CONFLICT(key) DO UPDATE SET value=excluded.value
                """,
                (
                    ("push_enabled", "1" if enabled else "0"),
                    (
                        "push_relay_url",
                        str(relay_url or "").strip().rstrip("/"),
                    ),
                ),
            )

    def mobile_diagnostic_limit(self):
        with self._lock, self._connect() as connection:
            return self._mobile_diagnostic_limit_in_connection(connection)

    def _mobile_diagnostic_limit_in_connection(self, connection):
        row = connection.execute(
            "SELECT value FROM meta WHERE key='mobile_diagnostic_limit'"
        ).fetchone()
        value = row["value"] if row is not None else DEFAULT_MOBILE_DIAGNOSTIC_LIMIT
        if row is None:
            connection.execute(
                "INSERT INTO meta(key, value) VALUES('mobile_diagnostic_limit', ?)",
                (str(value),),
            )
        try:
            return max(MIN_MOBILE_DIAGNOSTIC_LIMIT, min(
                MAX_MOBILE_DIAGNOSTIC_LIMIT, int(value)
            ))
        except (TypeError, ValueError):
            return DEFAULT_MOBILE_DIAGNOSTIC_LIMIT

    def set_mobile_diagnostic_limit(self, value):
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Invalid mobile diagnostic history limit")
        if not MIN_MOBILE_DIAGNOSTIC_LIMIT <= value <= MAX_MOBILE_DIAGNOSTIC_LIMIT:
            raise ValueError("Invalid mobile diagnostic history limit")
        self.set_meta("mobile_diagnostic_limit", value)
        self._trim_mobile_diagnostics(value)

    def _trim_mobile_diagnostics(self, limit, connection=None):
        query = """
            DELETE FROM mobile_diagnostics
            WHERE id NOT IN (
                SELECT id FROM mobile_diagnostics ORDER BY id DESC LIMIT ?
            )
        """
        if connection is not None:
            connection.execute(query, (int(limit),))
            return
        with self._lock, self._connect() as connection:
            connection.execute(query, (int(limit),))

    def _mobile_diagnostic_in_connection(
            self, connection, severity, code, message, device_id="",
            device_name="", username=""):
        connection.execute(
            """
            INSERT INTO mobile_diagnostics(
                device_id, device_name, username, severity, code, message, request_id, created
            ) VALUES(?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(device_id or "")[:128], str(device_name or "")[:160],
                str(username or "")[:160], str(severity or "info")[:16],
                str(code or "")[:80], str(message or "")[:1000],
                getattr(web.ctx, "api_v1_request_id", ""), time.time(),
            ),
        )
        self._trim_mobile_diagnostics(
            self._mobile_diagnostic_limit_in_connection(connection), connection
        )

    def mobile_diagnostic(self, severity, code, message, device_id="",
                          device_name="", username=""):
        """Persist a redacted mobile-client diagnostic record.

        This table deliberately accepts only caller-selected descriptive fields.
        Refresh, access and push secrets must never be passed to it.
        """
        with self._lock, self._connect() as connection:
            self._mobile_diagnostic_in_connection(
                connection, severity, code, message, device_id, device_name, username
            )

    def mobile_diagnostics(self, device_id="", username="", search=""):
        clauses = []
        values = []
        if device_id:
            clauses.append("device_id=?")
            values.append(str(device_id))
        if username:
            clauses.append("username=?")
            values.append(str(username))
        if search:
            fields = ("device_name", "username", "code", "message", "request_id")
            clauses.append("(" + " OR ".join(field + " LIKE ? ESCAPE '!'" for field in fields) + ")")
            search = "%{}%".format(str(search).replace("!", "!!").replace("%", "!%").replace("_", "!_"))
            values.extend([search] * len(fields))
        query = "SELECT * FROM mobile_diagnostics"
        if clauses:
            query += " WHERE " + " AND ".join(clauses)
        query += " ORDER BY id DESC"
        with self._lock, self._connect() as connection:
            rows = connection.execute(query, values).fetchall()
        return [
            {
                "id": row["id"], "device_id": row["device_id"],
                "device_name": row["device_name"], "username": row["username"],
                "severity": row["severity"], "code": row["code"],
                "request_id": row["request_id"],
                "message": row["message"], "created": _iso_timestamp(row["created"]),
            }
            for row in rows
        ]

    def clear_mobile_diagnostics(self):
        with self._lock, self._connect() as connection:
            connection.execute("DELETE FROM mobile_diagnostics")

    def instance_id(self):
        return self.meta("instance_id", lambda: str(uuid.uuid4()))

    def signing_secret(self):
        return self.meta("signing_secret", lambda: secrets.token_urlsafe(48))

    def create_restore_challenge(
            self, purpose, username, device_id, challenge, lifetime=300):
        now = time.time()
        challenge_id = str(uuid.uuid4())
        with self._lock, self._connect() as connection:
            connection.execute(
                "DELETE FROM restore_challenges WHERE expires<?", (now,)
            )
            connection.execute(
                """
                INSERT INTO restore_challenges(
                    id, purpose, username, device_id, challenge, expires,
                    attempts, created
                ) VALUES(?, ?, ?, ?, ?, ?, 0, ?)
                """,
                (
                    challenge_id, str(purpose), str(username), str(device_id),
                    sqlite3.Binary(bytes(challenge)), now + lifetime, now,
                ),
            )
        return challenge_id

    def restore_challenge(self, challenge_id, purpose):
        now = time.time()
        with self._lock, self._connect() as connection:
            row = connection.execute(
                """
                SELECT * FROM restore_challenges
                WHERE id=? AND purpose=? AND expires>=?
                """,
                (str(challenge_id), str(purpose), now),
            ).fetchone()
            if row is None:
                return None
            connection.execute(
                "DELETE FROM restore_challenges WHERE id=?",
                (str(challenge_id),),
            )
            return dict(row)

    def consume_restore_challenge(self, challenge_id):
        with self._lock, self._connect() as connection:
            connection.execute(
                "DELETE FROM restore_challenges WHERE id=?",
                (str(challenge_id),),
            )

    def save_restore_credential(
            self, credential_id, username, role, scopes, device_id,
            public_key, sign_count, origin):
        now = time.time()
        credential_id = bytes(credential_id)
        with self._lock, self._connect() as connection:
            connection.execute(
                """
                UPDATE restore_credentials SET revoked=?
                WHERE username=? AND device_id=? AND revoked IS NULL
                """,
                (now, str(username), str(device_id)),
            )
            connection.execute(
                """
                INSERT INTO restore_credentials(
                    credential_id, username, device_id, public_key,
                    role, scopes, sign_count, origin, created, last_used, revoked
                ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL)
                ON CONFLICT(credential_id) DO UPDATE SET
                    username=excluded.username,
                    role=excluded.role,
                    scopes=excluded.scopes,
                    device_id=excluded.device_id,
                    public_key=excluded.public_key,
                    sign_count=excluded.sign_count,
                    origin=excluded.origin,
                    last_used=excluded.last_used,
                    revoked=NULL
                """,
                (
                    sqlite3.Binary(credential_id), str(username),
                    str(device_id), sqlite3.Binary(bytes(public_key)),
                    str(role), json.dumps(sorted(set(scopes))),
                    int(sign_count), str(origin), now, now,
                ),
            )

    def restore_credentials(self, username):
        with self._lock, self._connect() as connection:
            rows = connection.execute(
                """
                SELECT * FROM restore_credentials
                WHERE username=? AND revoked IS NULL
                ORDER BY last_used DESC
                """,
                (str(username),),
            ).fetchall()
            return [dict(row) for row in rows]

    def restore_credential(self, credential_id):
        with self._lock, self._connect() as connection:
            row = connection.execute(
                """
                SELECT * FROM restore_credentials
                WHERE credential_id=? AND revoked IS NULL
                """,
                (sqlite3.Binary(bytes(credential_id)),),
            ).fetchone()
            return None if row is None else dict(row)

    def update_restore_credential(self, credential_id, sign_count):
        with self._lock, self._connect() as connection:
            connection.execute(
                """
                UPDATE restore_credentials
                SET sign_count=?, last_used=?
                WHERE credential_id=? AND revoked IS NULL
                """,
                (
                    int(sign_count), time.time(),
                    sqlite3.Binary(bytes(credential_id)),
                ),
            )

    def issue_refresh_token(
            self, username, role, scopes, device_id, device_name,
            app_version="", lifetime=DEFAULT_REFRESH_LIFETIME):
        now = time.time()
        device_id = str(device_id or uuid.uuid4())
        token_id = str(uuid.uuid4())
        token = secrets.token_urlsafe(48)
        scopes_json = json.dumps(sorted(set(scopes)), separators=(",", ":"))
        with self._lock, self._connect() as connection:
            existing = connection.execute(
                "SELECT username, name, revoked FROM devices WHERE id=?", (device_id,)
            ).fetchone()
            reauthenticated = existing is not None and existing["username"] == username
            if existing is not None and existing["username"] != username:
                # A client-supplied identifier must never take over a device
                # paired by another account.
                device_id = str(uuid.uuid4())
            connection.execute(
                """
                INSERT INTO devices(
                    id, username, role, name, app_version, created, last_seen, revoked
                ) VALUES(?, ?, ?, ?, ?, ?, ?, NULL)
                ON CONFLICT(id) DO UPDATE SET
                    username=excluded.username,
                    role=excluded.role,
                    name=excluded.name,
                    app_version=excluded.app_version,
                    last_seen=excluded.last_seen,
                    revoked=NULL
                """,
                (
                    device_id, username, role, str(device_name or "Android"),
                    str(app_version or ""), now, now,
                ),
            )
            self._mobile_diagnostic_in_connection(
                connection, "info", "device_reauthenticated" if reauthenticated else "device_paired",
                "The mobile device signed in again; its previous token session was replaced."
                if reauthenticated else "The mobile device was paired.",
                device_id, str(device_name or "Android"), username,
            )
            connection.execute(
                """
                UPDATE refresh_tokens
                SET revoked=?, replaced_by=NULL
                WHERE device_id=?
                """,
                (now, device_id),
            )
            connection.execute(
                """
                INSERT INTO refresh_tokens(
                    id, device_id, token_hash, scopes, created, expires,
                    last_used, revoked, replaced_by
                ) VALUES(?, ?, ?, ?, ?, ?, ?, NULL, NULL)
                """,
                (
                    token_id, device_id, _token_hash(token), scopes_json,
                    now, now + lifetime, now,
                ),
            )
        return {
            "id": token_id,
            "token": token,
            "device_id": device_id,
            "expires": now + lifetime,
            "scopes": json.loads(scopes_json),
        }

    def rotate_refresh_token(self, token, lifetime=DEFAULT_REFRESH_LIFETIME):
        with self._lock, self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            now = time.time()
            row = connection.execute(
                """
                SELECT r.*, d.username, d.role, d.name, d.app_version, d.revoked AS device_revoked
                FROM refresh_tokens r
                JOIN devices d ON d.id=r.device_id
                WHERE r.token_hash=?
                """,
                (_token_hash(token),),
            ).fetchone()
            if row is None:
                self._mobile_diagnostic_in_connection(
                    connection, "error", "refresh_token_unknown",
                    "The refresh token was not found. It may belong to an earlier OSPy database or installation.",
                )
                return None
            if row["device_revoked"] is not None:
                self._mobile_diagnostic_in_connection(
                    connection, "error", "refresh_device_revoked",
                    "The refresh token was rejected because the paired device was revoked.",
                    row["device_id"], row["name"], row["username"],
                )
                return None
            if row["expires"] <= now:
                self._mobile_diagnostic_in_connection(
                    connection, "error", "refresh_token_expired",
                    "The refresh token was rejected because it expired.",
                    row["device_id"], row["name"], row["username"],
                )
                return None
            successor = None
            if row["replaced_by"]:
                successor = connection.execute(
                    "SELECT id, device_id, revoked, replaced_by, expires "
                    "FROM refresh_tokens WHERE id=?", (row["replaced_by"],)
                ).fetchone()
            recoverable_successor = bool(
                successor is not None and successor["device_id"] == row["device_id"] and
                successor["revoked"] is None and not successor["replaced_by"] and
                successor["expires"] > now
            )
            recovery_retry = bool(
                row["revoked"] is not None and recoverable_successor and
                abs(row["last_used"] - row["revoked"]) < 0.001 and
                (row["recovery_state"] == 1 or
                 (row["recovery_state"] == 0 and
                  now - row["revoked"] <= REFRESH_RECOVERY_GRACE))
            )
            if ((row["revoked"] is not None or row["replaced_by"]) and
                    not recovery_retry):
                self._mobile_diagnostic_in_connection(
                    connection, "error", "refresh_token_replayed",
                    "The refresh token was rejected because it had already been replaced or revoked.",
                    row["device_id"], row["name"], row["username"],
                )
                return None
            replacement_id = str(uuid.uuid4())
            replacement_token = secrets.token_urlsafe(48)
            replacement_expires = now + lifetime
            connection.execute(
                """
                INSERT INTO refresh_tokens(
                    id, device_id, token_hash, scopes, created, expires,
                    last_used, revoked, replaced_by
                ) VALUES(?, ?, ?, ?, ?, ?, ?, NULL, NULL)
                """,
                (
                    replacement_id, row["device_id"],
                    _token_hash(replacement_token), row["scopes"], now,
                    replacement_expires, now,
                ),
            )
            if recovery_retry:
                # The abandoned replacement must not leave a second active
                # branch after recovery. Consume the retry only once.
                connection.execute(
                    "UPDATE refresh_tokens SET revoked=?, replaced_by=NULL WHERE id=?",
                    (now, successor["id"]),
                )
                connection.execute(
                    "UPDATE refresh_tokens SET replaced_by=?, last_used=?, recovery_state=2 WHERE id=?",
                    (
                        replacement_id,
                        max(now, row["revoked"] + 1.0),
                        row["id"],
                    ),
                )
            else:
                connection.execute(
                    "UPDATE refresh_tokens SET revoked=?, replaced_by=?, last_used=?, recovery_state=1 WHERE id=?",
                    (now, replacement_id, now, row["id"]),
                )
            self._mobile_diagnostic_in_connection(
                connection, "warning" if recovery_retry else "info",
                "refresh_token_recovered" if recovery_retry else "refresh_token_rotated",
                "A replaced refresh token was recovered once after an interrupted client update."
                if recovery_retry else "The mobile refresh token was renewed.",
                row["device_id"], row["name"], row["username"],
            )
            return {
                "id": replacement_id,
                "token": replacement_token,
                "device_id": row["device_id"],
                "expires": replacement_expires,
                "scopes": json.loads(row["scopes"]),
                "username": row["username"],
                "role": row["role"],
            }

    def active_token_session(self, token_id, device_id):
        with self._lock, self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            now = time.time()
            row = connection.execute(
                """
                SELECT r.id, r.scopes, r.expires, r.revoked, r.replaced_by,
                       d.id AS device_id, d.username, d.role, d.revoked AS device_revoked
                FROM refresh_tokens r
                JOIN devices d ON d.id=r.device_id
                WHERE r.id=? AND d.id=?
                """,
                (token_id, device_id),
            ).fetchone()
            if (
                row is None or
                (row["revoked"] is not None and row["replaced_by"] is None) or
                row["device_revoked"] is not None or row["expires"] <= now
            ):
                return None
            connection.execute(
                "UPDATE devices SET last_seen=? WHERE id=?", (now, device_id)
            )
            # A request bearing the replacement session proves the phone has
            # received it. Its predecessor must then stop being recoverable.
            connection.execute(
                "UPDATE refresh_tokens SET recovery_state=2 "
                "WHERE replaced_by=? AND recovery_state=1", (token_id,)
            )
            return {
                "username": row["username"],
                "role": row["role"],
                "scopes": json.loads(row["scopes"]),
                "device_id": row["device_id"],
                "token_id": row["id"],
            }

    def revoke_refresh_token(self, token_id):
        with self._lock, self._connect() as connection:
            row = connection.execute(
                """
                SELECT r.device_id, d.name, d.username FROM refresh_tokens r
                JOIN devices d ON d.id=r.device_id WHERE r.id=?
                """, (token_id,)
            ).fetchone()
            if row is not None:
                connection.execute(
                    "UPDATE refresh_tokens SET revoked=?, replaced_by=NULL WHERE device_id=?",
                    (time.time(), row["device_id"]),
                )
                self._mobile_diagnostic_in_connection(
                    connection, "warning", "device_signed_out",
                    "The mobile device signed out and its refresh-token session was revoked.",
                    row["device_id"], row["name"], row["username"],
                )

    def revoke_device(self, device_id):
        now = time.time()
        with self._lock, self._connect() as connection:
            device = connection.execute(
                "SELECT name, username FROM devices WHERE id=?", (device_id,)
            ).fetchone()
            connection.execute(
                "UPDATE devices SET revoked=? WHERE id=? AND revoked IS NULL",
                (now, device_id),
            )
            connection.execute(
                "UPDATE refresh_tokens SET revoked=? WHERE device_id=? AND revoked IS NULL",
                (now, device_id),
            )
            connection.execute(
                "UPDATE restore_credentials SET revoked=? "
                "WHERE device_id=? AND revoked IS NULL",
                (now, device_id),
            )
            connection.execute(
                "DELETE FROM push_subscriptions WHERE device_id=?", (device_id,)
            )
            if device is not None:
                self._mobile_diagnostic_in_connection(
                    connection, "warning", "device_revoked",
                    "The paired mobile device was revoked; its tokens and push subscription were removed.",
                    device_id, device["name"], device["username"],
                )

    def delete_revoked_device(self, device_id):
        """Permanently delete one already-revoked device and its token history."""
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT revoked FROM devices WHERE id=?", (device_id,)
            ).fetchone()
            if row is None or row["revoked"] is None:
                return False
            connection.execute(
                "DELETE FROM restore_credentials WHERE device_id=?", (device_id,)
            )
            connection.execute("DELETE FROM devices WHERE id=?", (device_id,))
            return True

    def delete_all_revoked_devices(self):
        """Permanently delete all revoked devices and return their count."""
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT COUNT(*) AS count FROM devices WHERE revoked IS NOT NULL"
            ).fetchone()
            count = int(row["count"])
            if count:
                connection.execute(
                    "DELETE FROM restore_credentials WHERE device_id IN "
                    "(SELECT id FROM devices WHERE revoked IS NOT NULL)"
                )
                connection.execute(
                    "DELETE FROM devices WHERE revoked IS NOT NULL"
                )
            return count

    def devices(self, username=None):
        query = "SELECT * FROM devices"
        values = ()
        if username:
            query += " WHERE username=?"
            values = (username,)
        query += " ORDER BY last_seen DESC"
        with self._lock, self._connect() as connection:
            rows = connection.execute(query, values).fetchall()
        return [
            {
                "id": row["id"],
                "username": row["username"],
                "role": row["role"],
                "name": row["name"],
                "app_version": row["app_version"],
                "created": _iso_timestamp(row["created"]),
                "last_seen": _iso_timestamp(row["last_seen"]),
                "revoked": _iso_timestamp(row["revoked"]),
            }
            for row in rows
        ]

    @staticmethod
    def _push_row(row, include_secret=False):
        if row is None:
            return None
        result = {
            "device_id": row["device_id"],
            "subscription_id": row["subscription_id"],
            "enabled": bool(row["enabled"]),
            "categories": json.loads(row["categories"] or "[]"),
            "registered": _iso_timestamp(row["registered"]),
            "updated": _iso_timestamp(row["updated"]),
            "last_success": _iso_timestamp(row["last_success"]),
            "last_failure": _iso_timestamp(row["last_failure"]),
            "failure_reason": row["failure_reason"],
        }
        if include_secret:
            result["send_secret"] = row["send_secret"]
        return result

    def push_subscription(self, device_id, include_secret=False):
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM push_subscriptions WHERE device_id=?", (device_id,)
            ).fetchone()
        return self._push_row(row, include_secret)

    def save_push_subscription(
            self, device_id, subscription_id, send_secret, enabled=True,
            categories=None):
        categories = sorted(set(
            PUSH_CATEGORIES if categories is None else categories
        ))
        if not categories or any(item not in PUSH_CATEGORIES for item in categories):
            raise ValueError("Invalid push category")
        now = time.time()
        categories_json = json.dumps(categories, separators=(",", ":"))
        with self._lock, self._connect() as connection:
            device = connection.execute(
                "SELECT revoked FROM devices WHERE id=?", (device_id,)
            ).fetchone()
            if device is None or device["revoked"] is not None:
                raise KeyError("Device does not exist or is revoked")
            owner = connection.execute(
                "SELECT device_id FROM push_subscriptions WHERE subscription_id=?",
                (str(subscription_id),),
            ).fetchone()
            if owner is not None and owner["device_id"] != device_id:
                raise ValueError("Push subscription is already assigned")
            connection.execute(
                """
                INSERT INTO push_subscriptions(
                    device_id, subscription_id, send_secret, enabled, categories,
                    registered, updated, last_success, last_failure, failure_reason
                ) VALUES(?, ?, ?, ?, ?, ?, ?, NULL, NULL, '')
                ON CONFLICT(device_id) DO UPDATE SET
                    subscription_id=excluded.subscription_id,
                    send_secret=excluded.send_secret,
                    enabled=excluded.enabled,
                    categories=excluded.categories,
                    updated=excluded.updated,
                    last_failure=NULL,
                    failure_reason=''
                """,
                (
                    device_id, str(subscription_id), str(send_secret),
                    1 if enabled else 0, categories_json, now, now,
                ),
            )
        return self.push_subscription(device_id)

    def update_push_preferences(self, device_id, enabled, categories):
        categories = sorted(set(categories or []))
        if not categories or any(item not in PUSH_CATEGORIES for item in categories):
            raise ValueError("Invalid push category")
        with self._lock, self._connect() as connection:
            cursor = connection.execute(
                """
                UPDATE push_subscriptions
                SET enabled=?, categories=?, updated=?
                WHERE device_id=?
                """,
                (
                    1 if enabled else 0,
                    json.dumps(categories, separators=(",", ":")),
                    time.time(), device_id,
                ),
            )
            if cursor.rowcount < 1:
                raise KeyError("Push subscription does not exist")
        return self.push_subscription(device_id)

    def delete_push_subscription(self, device_id):
        with self._lock, self._connect() as connection:
            connection.execute(
                "DELETE FROM push_subscriptions WHERE device_id=?", (device_id,)
            )

    def push_subscriptions(self, category=None, include_secret=False):
        query = """
            SELECT p.* FROM push_subscriptions p
            JOIN devices d ON d.id=p.device_id
            WHERE p.enabled=1 AND d.revoked IS NULL
        """
        with self._lock, self._connect() as connection:
            rows = connection.execute(query).fetchall()
        items = [self._push_row(row, include_secret) for row in rows]
        if category:
            items = [item for item in items if category in item["categories"]]
        return items

    def devices_with_push(self):
        devices = self.devices()
        subscriptions = {
            item["device_id"]: item for item in self.push_subscriptions()
        }
        # Disabled subscriptions are intentionally included in administration.
        with self._lock, self._connect() as connection:
            rows = connection.execute("SELECT * FROM push_subscriptions").fetchall()
        subscriptions.update({
            row["device_id"]: self._push_row(row) for row in rows
        })
        for device in devices:
            device["push"] = subscriptions.get(device["id"])
        return devices

    def record_push_result(self, device_id, success, reason=""):
        now = time.time()
        with self._lock, self._connect() as connection:
            device = connection.execute(
                "SELECT name, username FROM devices WHERE id=?", (device_id,)
            ).fetchone()
            if success:
                connection.execute(
                    """
                    UPDATE push_subscriptions
                    SET last_success=?, failure_reason='' WHERE device_id=?
                    """,
                    (now, device_id),
                )
                if device is not None:
                    self._mobile_diagnostic_in_connection(
                        connection, "info", "push_delivered",
                        "The push relay accepted a notification for delivery.",
                        device_id, device["name"], device["username"],
                    )
            else:
                connection.execute(
                    """
                    UPDATE push_subscriptions
                    SET last_failure=?, failure_reason=? WHERE device_id=?
                    """,
                    (now, str(reason or "")[:240], device_id),
                )
                if device is not None:
                    self._mobile_diagnostic_in_connection(
                        connection, "error", "push_delivery_failed",
                        "Push relay delivery failed: {}".format(str(reason or "unknown error")[:240]),
                        device_id, device["name"], device["username"],
                    )

    def create_login_challenge(self, username, nonce, code_hash, expires):
        challenge_id = str(uuid.uuid4())
        with self._lock, self._connect() as connection:
            connection.execute(
                """
                INSERT INTO login_challenges(
                    id, username, nonce, code_hash, expires, attempts, created
                ) VALUES(?, ?, ?, ?, ?, 0, ?)
                """,
                (
                    challenge_id, username, nonce, code_hash,
                    float(expires), time.time(),
                ),
            )
            connection.execute(
                "DELETE FROM login_challenges WHERE expires<?", (time.time(),)
            )
        return challenge_id

    def login_challenge(self, challenge_id, username):
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM login_challenges WHERE id=? AND username=?",
                (challenge_id, username),
            ).fetchone()
            if row is None or row["expires"] <= time.time() or row["attempts"] >= 5:
                return None
            connection.execute(
                "UPDATE login_challenges SET attempts=attempts+1 WHERE id=?",
                (challenge_id,),
            )
            return dict(row)

    def consume_login_challenge(self, challenge_id):
        with self._lock, self._connect() as connection:
            connection.execute(
                "DELETE FROM login_challenges WHERE id=?", (challenge_id,)
            )

    def add_notification(
            self, event_type, severity, code, title, message="", data=None):
        now = time.time()
        payload = json.dumps(data or {}, separators=(",", ":"), ensure_ascii=False)
        with self._lock, self._connect() as connection:
            cursor = connection.execute(
                """
                INSERT INTO notifications(
                    event_type, severity, code, title, message, data, created, acknowledged
                ) VALUES(?, ?, ?, ?, ?, ?, ?, NULL)
                """,
                (event_type, severity, code, title, message, payload, now),
            )
            notification_id = cursor.lastrowid
            connection.execute(
                """
                DELETE FROM notifications
                WHERE id IN (
                    SELECT id FROM notifications ORDER BY id DESC LIMIT -1 OFFSET ?
                )
                """,
                (MAX_NOTIFICATIONS,),
            )
        return notification_id

    def notifications(self, cursor=None, limit=100, unread=False):
        limit = max(1, min(int(limit or 100), 500))
        clauses = []
        values = []
        if cursor:
            clauses.append("id < ?")
            values.append(int(cursor))
        if unread:
            clauses.append("acknowledged IS NULL")
        query = "SELECT * FROM notifications"
        if clauses:
            query += " WHERE " + " AND ".join(clauses)
        query += " ORDER BY id DESC LIMIT ?"
        values.append(limit + 1)
        with self._lock, self._connect() as connection:
            rows = connection.execute(query, values).fetchall()
        has_more = len(rows) > limit
        rows = rows[:limit]
        items = []
        for row in rows:
            item = dict(row)
            item["data"] = json.loads(item["data"] or "{}")
            item["created"] = _iso_timestamp(item["created"])
            item["acknowledged"] = _iso_timestamp(item["acknowledged"])
            items.append(item)
        return {
            "items": items,
            "next_cursor": str(items[-1]["id"]) if has_more and items else None,
            "has_more": has_more,
        }

    def unread_notification_count(self):
        with self._lock, self._connect() as connection:
            return int(connection.execute(
                "SELECT COUNT(*) FROM notifications WHERE acknowledged IS NULL"
            ).fetchone()[0])

    def acknowledge_notification(self, notification_id=None):
        now = time.time()
        with self._lock, self._connect() as connection:
            if notification_id is None:
                connection.execute(
                    "UPDATE notifications SET acknowledged=? WHERE acknowledged IS NULL",
                    (now,),
                )
            else:
                connection.execute(
                    "UPDATE notifications SET acknowledged=? WHERE id=?",
                    (now, int(notification_id)),
                )

    def create_operation(self, kind):
        operation_id = str(uuid.uuid4())
        now = time.time()
        with self._lock, self._connect() as connection:
            connection.execute(
                """
                INSERT INTO operations(id, kind, status, progress, result, error, created, updated)
                VALUES(?, ?, 'pending', 0, '{}', '', ?, ?)
                """,
                (operation_id, kind, now, now),
            )
            connection.execute(
                """
                DELETE FROM operations
                WHERE id IN (
                    SELECT id FROM operations ORDER BY updated DESC LIMIT -1 OFFSET ?
                )
                """,
                (MAX_OPERATIONS,),
            )
        return operation_id

    def update_operation(
            self, operation_id, status=None, progress=None, result=None, error=None):
        fields = ["updated=?"]
        values = [time.time()]
        for name, value in (
            ("status", status), ("progress", progress), ("error", error)
        ):
            if value is not None:
                fields.append(name + "=?")
                values.append(value)
        if result is not None:
            fields.append("result=?")
            values.append(json.dumps(result, separators=(",", ":"), ensure_ascii=False))
        values.append(operation_id)
        with self._lock, self._connect() as connection:
            connection.execute(
                "UPDATE operations SET {} WHERE id=?".format(", ".join(fields)),
                values,
            )

    def operation(self, operation_id):
        with self._lock, self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM operations WHERE id=?", (operation_id,)
            ).fetchone()
        if row is None:
            return None
        value = dict(row)
        value["result"] = json.loads(value["result"] or "{}")
        value["created"] = _iso_timestamp(value["created"])
        value["updated"] = _iso_timestamp(value["updated"])
        return value


mobile_store = MobileStore()
