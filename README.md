# \# Genesee Kids Events Pipeline

# 

# An automated Data Engineering pipeline that extracts \*\*Infant/Toddler\*\* events from the Genesee District Library (LocalHop API), stores raw payloads in SQLite, and prepares clean, deduplicated event records for a weekly automated email summary via GitHub Actions.

# 

# \## Architecture \& Current Status

# 

# \- \*\*Source:\*\* LocalHop API (`https://api.getlocalhop.com/1/classes/EventInstance`)

# \- \*\*Database:\*\* SQLite (`events.db`)

# &#x20; - `raw\_events`: Append-only table storing raw JSON payloads per run (`run\_id`, `fetched\_at`, `age\_group\_filter`, `raw\_payload`).

# &#x20; - `events`: Normalized, upsert-ready table with foreign keys and `UNIQUE` constraints (next stage).

# &#x20; - `age\_groups`: Seeded with `gOFLXydJpC` (`Infant/Toddler`).

# 

# \### Progress

# \- \[x] SQLite schema designed and verified (`raw\_events`, `events`, `age\_groups`).

# \- \[x] Reverse-engineered LocalHop Parse API endpoint \& required headers (`X-Parse-Application-Id`, `Origin`, `Referer`, `User-Agent`).

# \- \[x] `src/extract.py` successfully fetches `EventInstance` data and inserts raw JSON payloads into `raw\_events`.

# \- \[x] Verified `Infant/Toddler` (`gOFLXydJpC`) filtering inside `organizationAgeGroups` (82 matched out of 131 instances in the initial test run).

# \- \[ ] Make `standardStartDate` range dynamic in `src/extract.py`.

# \- \[ ] Build `src/transform.py` to parse raw JSON payloads and upsert records into `events`.

# \- \[ ] Automate weekly execution and email digest using GitHub Actions.

# 

# \## Setup \& Usage

# 

# 1\. Run the extraction script:

# &#x20;  ```bash

# &#x20;  python src/extract.py

