from __future__ import annotations

from backend.db import get_connection, initialize_schema

import streamlit as st


def fetch_raw_row_count() -> int:
    connection = get_connection()
    initialize_schema(connection)
    row_count = connection.execute("SELECT COUNT(*) FROM raw_events").fetchone()[0]
    connection.close()
    return int(row_count)


def main() -> None:
    st.set_page_config(page_title="Pipeline Dashboard", layout="wide")
    st.title("Pipeline Dashboard")
    st.caption("Scaffold only: raw ingestion is wired, transforms and metrics come next.")
    st.metric("Raw Events", fetch_raw_row_count())


if __name__ == "__main__":
    main()
