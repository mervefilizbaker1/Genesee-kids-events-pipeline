PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS age_groups (
    age_group_id TEXT PRIMARY KEY,
    age_group_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS raw_events (
    raw_events_id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT,
    source_name TEXT NOT NULL,
    age_group_filter TEXT NOT NULL,
    raw_payload TEXT NOT NULL,
    fetched_at TEXT NOT NULL,
    activity_start TEXT
);

CREATE TABLE IF NOT EXISTS events (
    events_table_id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id TEXT NOT NULL,
    instance_id TEXT NOT NULL,
    title TEXT NOT NULL,
    branch_name TEXT,
    start_at TEXT NOT NULL,
    end_at TEXT,
    event_url TEXT,
    age_group_id TEXT NOT NULL,
    registration_status TEXT DEFAULT 'unknown'
        CHECK (registration_status IN ('required', 'not_required', 'unknown')),
    registration_url TEXT,
    updated_at TEXT NOT NULL,
    UNIQUE (event_id, instance_id),
    CONSTRAINT fk_events_age_group
        FOREIGN KEY (age_group_id)
        REFERENCES age_groups (age_group_id)
);

CREATE INDEX IF NOT EXISTS idx_events_start_at
    ON events (start_at);

CREATE INDEX IF NOT EXISTS idx_raw_events_fetched_at
    ON raw_events (fetched_at);

CREATE INDEX IF NOT EXISTS idx_raw_events_activity_start
    ON raw_events (activity_start);

INSERT OR IGNORE INTO age_groups (age_group_id, age_group_name)
VALUES ('gOFLXydJpC', 'Infant/Toddler');