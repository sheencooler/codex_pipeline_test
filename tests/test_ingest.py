from __future__ import annotations

from pathlib import Path

from backend.ingest import ingest_csv


def test_ingest_csv_loads_all_rows(tmp_path: Path) -> None:
    csv_path = Path("data/sample.csv")
    db_path = tmp_path / "test.duckdb"

    row_count = ingest_csv(csv_path=csv_path, db_path=db_path)

    assert row_count == 50
