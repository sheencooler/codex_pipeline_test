CREATE TABLE IF NOT EXISTS raw_events (
    event_time TIMESTAMP NOT NULL,
    user_id VARCHAR NOT NULL,
    event_name VARCHAR NOT NULL,
    category VARCHAR NOT NULL,
    amount DOUBLE NOT NULL
);
