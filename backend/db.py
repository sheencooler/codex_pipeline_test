from __future__ import annotations

from pathlib import Path

import duckdb


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
SQL_DIR = Path(__file__).resolve().parent / "sql"
DEFAULT_DB_PATH = DATA_DIR / "warehouse.duckdb"
RAW_EVENTS_SCHEMA_PATH = SQL_DIR / "raw_events.sql"


def get_connection(db_path: Path | None = None) -> duckdb.DuckDBPyConnection:
    target = db_path or DEFAULT_DB_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(str(target))


def initialize_schema(connection: duckdb.DuckDBPyConnection) -> None:
    schema_sql = RAW_EVENTS_SCHEMA_PATH.read_text(encoding="utf-8")
    connection.execute(schema_sql)
