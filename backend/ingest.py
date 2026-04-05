from __future__ import annotations

import argparse
from pathlib import Path

from backend.db import DEFAULT_DB_PATH, ROOT_DIR, get_connection, initialize_schema


DEFAULT_CSV_PATH = ROOT_DIR / "data" / "sample.csv"


def ingest_csv(csv_path: Path, db_path: Path = DEFAULT_DB_PATH) -> int:
    connection = get_connection(db_path)
    initialize_schema(connection)

    connection.execute("DELETE FROM raw_events")
    connection.execute(
        """
        INSERT INTO raw_events
        SELECT
            CAST(event_time AS TIMESTAMP),
            CAST(user_id AS VARCHAR),
            CAST(event_name AS VARCHAR),
            CAST(category AS VARCHAR),
            CAST(amount AS DOUBLE)
        FROM read_csv_auto(?, header = true)
        """,
        [str(csv_path)],
    )
    row_count = connection.execute("SELECT COUNT(*) FROM raw_events").fetchone()[0]
    connection.close()
    return int(row_count)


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
