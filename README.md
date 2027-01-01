# Genesee Kids Events Pipeline

An automated Data Engineering pipeline that extracts **Infant/Toddler** events from the Genesee District Library (LocalHop API), stores raw payloads in SQLite, and prepares clean, deduplicated event records for a weekly automated email summary via GitHub Actions.

## Architecture & Current Status

- **Source:** LocalHop API (`https://api.getlocalhop.com/1/classes/EventInstance`)
- **Database:** SQLite (`events.db`)
  - `raw_events`: Append-only table storing raw JSON payloads per run (`run_id`, `fetched_at`, `age_group_filter`, `raw_payload`).
  - `events`: Normalized, upsert-ready table with foreign keys and `UNIQUE` constraints (next stage).
  - `age_groups`: Seeded with `gOFLXydJpC` (`Infant/Toddler`).

### Progress
- [x] SQLite schema designed and verified (`raw_events`, `events`, `age_groups`).
- [x] Reverse-engineered LocalHop Parse API endpoint & required headers (`X-Parse-Application-Id`, `Origin`, `Referer`, `User-Agent`).
- [x] `src/extract.py` successfully fetches `EventInstance` data and inserts raw JSON payloads into `raw_events`.
- [x] Verified `Infant/Toddler` (`gOFLXydJpC`) filtering inside `organizationAgeGroups` (82 matched out of 131 instances in the initial test run).
- [ ] Make `standardStartDate` range dynamic in `src/extract.py`.
- [ ] Build `src/transform.py` to parse raw JSON payloads and upsert records into `events`.
- [ ] Automate weekly execution and email digest using GitHub Actions.

## Setup & Usage

1. Run the extraction script:
   ```bash
   python src/extract.py
