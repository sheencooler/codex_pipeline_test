# codex_pipeline_test

MVP scaffold for a small local data pipeline:

- CSV input in `data/sample.csv`
- raw ingestion into DuckDB
- placeholder transform pipeline
- single-page Streamlit dashboard scaffold

## Stack

- Python 3.11
- `uv`
- DuckDB
- Streamlit
- Pydantic
- pytest

## Project Structure

```text
backend/
  db.py
  ingest.py
  models.py
  pipeline.py
  sql/
app/
  app.py
data/
  sample.csv
tests/
```

## Local Run

1. Install Python 3.11 if you do not already have it available to `uv`:

   ```bash
   uv python install 3.11
   ```

2. Create the environment and install dependencies:

   ```bash
   uv sync --python 3.11
   ```

3. Ingest the sample CSV into DuckDB and print the loaded row count:

   ```bash
   uv run python -m backend.ingest --csv data/sample.csv
   ```

4. Start the Streamlit app:

   ```bash
   uv run streamlit run app/app.py
   ```

5. Run tests:

   ```bash
   uv run pytest
   ```

## Expected Ingest Output

```text
Ingested 50 rows into raw_events
```
