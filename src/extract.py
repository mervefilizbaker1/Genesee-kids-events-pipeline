import json
import urllib.request

URL = "https://api.getlocalhop.com/1/classes/EventInstance?order=standardStartDate&limit=501&skip=0&include=event%2Cevent.eventCategories%2Cevent.ticketingConfig%2Cevent.ticketingConfig.ticketTypes%2Cevent.ticketingConfig.form%2Cevent.organizationAgeGroups%2Cevent.organizationAgeGroups.ageGroups%2Cevent.organizationAgeGroups.districtOrganizationAgeGroup%2CorganizationAgeGroups%2Cevent.organization&where=%7B%22type%22%3A%7B%22%24in%22%3A%5B%22event%22%2C%22class%22%2C%22camp%22%5D%7D%2C%22organization%22%3A%7B%22%24in%22%3A%5B%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22DyzectlFm5%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22gf2isO0Sph%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22cNOGqMxXnK%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22cG9O1sjLkB%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22Adjo0sBHt6%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22xcoct48knA%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22JY6COxnyXz%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%220KG311ZezL%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22ILjh8pUufR%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22HNBFpKZuwa%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22XUZZmEJ16S%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22avb8rXFAUy%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%2296jdYAA3hW%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%225lBcqwW9Ee%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22tn3VLDjvBj%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%229z5stg2Ujs%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22287X6t18xn%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%223vBo7w8jnC%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22WFwsrd6445%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22Organization%22%2C%22objectId%22%3A%22xNBoGh25Zp%22%7D%5D%7D%2C%22eventCategories%22%3A%7B%22%24in%22%3A%5B%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22QzZxhTWsS8%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22HjiCuBY13x%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22g2Fu6A4SoM%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22zTHP11OBAx%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22x6g5kfr7fF%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22H9R0dTUPGm%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%221TcBWT8Nmx%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22Wcq3w2ChQa%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22fJbQXsMpji%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22WNUXG3gO0h%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22E4o77qGNhw%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22SLxNPPqv2M%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%225VZyedmHVu%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22aysBsK7iWg%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22ajHAt0JIK8%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22VWWmsdl1xR%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%227aM712mQtm%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%2241hmyHIqPT%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22WuBEZSi918%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22AfRNcfbXkx%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22Xbd0NRRxFM%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22TkIb3fABXd%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22SMsPqCg3vK%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22nJk23T3Kab%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22NlpBOAStBd%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22S5Bcp9p3Ti%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22Od76Y7qAfu%22%7D%2C%7B%22__type%22%3A%22Pointer%22%2C%22className%22%3A%22EventCategory%22%2C%22objectId%22%3A%22LE4dH8YHsI%22%7D%5D%7D%2C%22standardStartDate%22%3A%7B%22%24gte%22%3A%7B%22__type%22%3A%22Date%22%2C%22iso%22%3A%222026-12-27T00%3A00%3A00.000Z%22%7D%2C%22%24lte%22%3A%7B%22__type%22%3A%22Date%22%2C%22iso%22%3A%222027-02-06T23%3A59%3A59.999Z%22%7D%7D%2C%22myCalendarOnly%22%3A%7B%22%24ne%22%3Atrue%7D%7D"


req = urllib.request.Request(
    URL,
    headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Origin": "https://www.thegdl.org",
    "Referer": "https://www.thegdl.org/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36",
    "X-Parse-Application-Id": "zesqKJEzK7ncFXe57x4uWc4Moow3I2wGCq7zFcqI",
}
)

with urllib.request.urlopen(req, timeout=30) as resp:
    payload = json.loads(resp.read().decode("utf-8"))

results = payload.get("results", [])
print("Status OK, count:", len(results))
if results:
    print("Keys:", list(results[0].keys()))

import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "events.db"
run_id = uuid.uuid4().hex[:12]
fetched_at = datetime.now(timezone.utc).isoformat()
first_start = results[0].get("standardStartDate", {}).get("iso") if results else None

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON;")
conn.execute(
    """
    INSERT INTO raw_events (run_id, source_name, age_group_filter, raw_payload, fetched_at, activity_start)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (run_id, "localhop_gdl", "gOFLXydJpC", json.dumps(payload, ensure_ascii=False), fetched_at, first_start),
)
conn.commit()
conn.close()
print("Saved to raw_events:", run_id)