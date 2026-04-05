from __future__ import annotations

from pathlib import Path

from backend.db import DEFAULT_DB_PATH, get_connection


TRANSFORM_SQL_DIR = Path(__file__).resolve().parent / "sql"


def run_pipeline(db_path: Path = DEFAULT_DB_PATH) -> int:
    connection = get_connection(db_path)
    raw_count = connection.execute("SELECT COUNT(*) FROM raw_events").fetchone()[0]
    connection.close()
    return int(raw_count)
