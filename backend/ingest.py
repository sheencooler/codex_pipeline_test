from __future__ import annotations

import argparse
import csv
from pathlib import Path

from pydantic import ValidationError

from backend.db import DEFAULT_DB_PATH, ROOT_DIR, get_connection, initialize_schema
from backend.models import RawEvent


DEFAULT_CSV_PATH = ROOT_DIR / "data" / "sample.csv"
REQUIRED_COLUMNS = {"event_time", "user_id", "event_name", "category", "amount"}


def _load_validated_rows(csv_path: Path) -> list[tuple[object, str, str, str, float]]:
    with csv_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        header = set(reader.fieldnames or [])
        missing_columns = sorted(REQUIRED_COLUMNS - header)

        if missing_columns:
            raise ValueError(f"CSV is missing required columns: {', '.join(missing_columns)}")

        rows: list[tuple[object, str, str, str, float]] = []
        for row_number, row in enumerate(reader, start=2):
            payload = {column: row[column] for column in REQUIRED_COLUMNS}
            try:
                event = RawEvent.model_validate(payload)
            except ValidationError as exc:
                raise ValueError(f"Invalid row {row_number}: {exc}") from exc

            rows.append(
                (
                    event.event_time,
                    event.user_id,
                    event.event_name,
                    event.category,
                    float(event.amount),
                )
            )

    return rows


def ingest_csv(csv_path: Path, db_path: Path = DEFAULT_DB_PATH) -> int:
    rows = _load_validated_rows(csv_path)
    connection = get_connection(db_path)
    initialize_schema(connection)

    connection.begin()
    try:
        connection.execute("DELETE FROM raw_events")
        connection.executemany(
            """
            INSERT INTO raw_events (
                event_time,
                user_id,
                event_name,
                category,
                amount
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            rows,
        )
        row_count = connection.execute("SELECT COUNT(*) FROM raw_events").fetchone()[0]
        connection.commit()
        return int(row_count)
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingest a CSV file into DuckDB raw_events.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV_PATH, help="Path to the CSV file to ingest.")
    parser.add_argument(
        "--db",
        type=Path,
        default=DEFAULT_DB_PATH,
        help="Path to the DuckDB database file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    row_count = ingest_csv(csv_path=args.csv, db_path=args.db)
    print(f"Ingested {row_count} rows into raw_events")


if __name__ == "__main__":
    main()
