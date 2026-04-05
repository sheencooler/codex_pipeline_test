from __future__ import annotations

from pathlib import Path

import duckdb

from backend.ingest import ingest_csv


def test_ingest_csv_loads_all_rows(tmp_path: Path) -> None:
    csv_path = Path("data/sample.csv")
    db_path = tmp_path / "test.duckdb"

    row_count = ingest_csv(csv_path=csv_path, db_path=db_path)

    assert row_count == 50


def test_ingest_csv_is_idempotent(tmp_path: Path) -> None:
    csv_path = Path("data/sample.csv")
    db_path = tmp_path / "test.duckdb"

    first_count = ingest_csv(csv_path=csv_path, db_path=db_path)
    second_count = ingest_csv(csv_path=csv_path, db_path=db_path)

    connection = duckdb.connect(str(db_path))
    persisted_count = connection.execute("SELECT COUNT(*) FROM raw_events").fetchone()[0]
    connection.close()

    assert first_count == 50
    assert second_count == 50
    assert persisted_count == 50
