#!/usr/bin/env python3
"""tracker.csv helper. Data folder = $JOB_PIPELINE_HOME, else the current folder.
Creates tracker.csv with the standard columns if it does not exist.

  python3 tracker.py upsert <job_id> key=value [key=value ...]
      Add or update the row for job_id. Unknown keys are refused.
      status=applied with no follow_up_date sets it N business days (preferences.tracker.follow_up_business_days, default 10) after date_applied.
  python3 tracker.py due [YYYY-MM-DD]
      List open applications whose follow_up_date is today or earlier.
  python3 tracker.py followed-up <job_id> [YYYY-MM-DD]
      Count one more follow-up sent and set the next follow-up date.
  python3 tracker.py summary [YYYY-MM-DD]
      Counts by status, and anything stuck in deciding/tailoring/ready_to_send for more than 7 days.
  python3 tracker.py list
"""
import csv, datetime as dt, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import data_root, prefs
ROOT = data_root()
PATH = os.path.join(ROOT, "tracker.csv")
TRK = prefs(ROOT).get("tracker") or {}
FOLLOW_UP_DAYS = int(TRK.get("follow_up_business_days", 10))
STATUSES = ["scored", "deciding", "tailoring", "ready_to_send", "applied", "interview",
            "offer", "rejected", "withdrawn", "skipped"]
CLOSED = {"offer", "rejected", "withdrawn", "skipped"}
# Weekends are skipped; stat holidays come from preferences.yaml > tracker.holidays.
HOLIDAYS = {str(h) for h in (TRK.get("holidays") or [])}   # YAML may load unquoted dates as date objects


def add_business_days(start, n):
    d = dt.date.fromisoformat(start)
    while n:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in HOLIDAYS:
            n -= 1
    return d.isoformat()


COLUMNS = ["job_id", "company", "role", "location", "source", "date_scored", "fit_can_get", "fit_wants",
           "verdict", "status", "date_applied", "applied_via", "materials_sent", "next_action",
           "follow_up_date", "contact", "job_file", "application_folder", "notes",
           "follow_ups_sent", "last_updated"]


def load():
    if not os.path.exists(PATH):
        return COLUMNS, []
    with open(PATH, newline="") as f:
        r = csv.DictReader(f)
        fields, rows = list(r.fieldnames), list(r)
    for c in COLUMNS:            # older trackers gain new columns on load
        if c not in fields:
            fields.append(c)
            for row in rows:
                row[c] = ""
    return fields, rows


def save(fields, rows):
    with open(PATH, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def upsert(job_id, pairs):
    fields, rows = load()
    upd = dict(p.split("=", 1) for p in pairs)
    bad = [k for k in upd if k not in fields]
    if bad:
        sys.exit(f"unknown columns: {bad}. Columns: {fields}")
    if "status" in upd and upd["status"] not in STATUSES:
        sys.exit(f"status must be one of {STATUSES}")
    row = next((r for r in rows if r["job_id"] == job_id), None)
    if row is None:
        row = {k: "" for k in fields}
        row["job_id"] = job_id
        rows.append(row)
    row.update(upd)
    row["last_updated"] = dt.date.today().isoformat()
    if row.get("status") == "applied" and not row.get("follow_up_date"):
        row["date_applied"] = row.get("date_applied") or dt.date.today().isoformat()
        row["follow_up_date"] = add_business_days(row["date_applied"], FOLLOW_UP_DAYS)
        row["next_action"] = row.get("next_action") or "Follow up by email if no reply"
    save(fields, rows)
    print({k: row[k] for k in ("job_id", "status", "date_applied", "follow_up_date", "next_action")})


def followed_up(job_id, today):
    fields, rows = load()
    row = next((r for r in rows if r["job_id"] == job_id), None)
    if row is None:
        sys.exit(f"no row for {job_id}")
    row["follow_ups_sent"] = str(int(row.get("follow_ups_sent") or 0) + 1)
    row["follow_up_date"] = add_business_days(today, FOLLOW_UP_DAYS)
    row["next_action"] = "Wait for reply"
    row["last_updated"] = today
    save(fields, rows)
    print({k: row[k] for k in ("job_id", "status", "follow_ups_sent", "follow_up_date")})


def summary(today):
    _, rows = load()
    order = STATUSES
    counts = {s: 0 for s in order}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    print("Pipeline: " + ", ".join(f"{s} {n}" for s, n in counts.items() if n))
    t = dt.date.fromisoformat(today)
    for r in rows:
        if r["status"] in ("deciding", "tailoring", "ready_to_send") and r.get("last_updated"):
            age = (t - dt.date.fromisoformat(r["last_updated"])).days
            if age > 7:
                print(f"  STUCK {age} days  {r['company']} - {r['role']}  [{r['status']}]")


def due(today):
    _, rows = load()
    hits = [r for r in rows if r["follow_up_date"] and r["status"] not in CLOSED
            and r["follow_up_date"] <= today]
    upcoming = sorted((r for r in rows if r["follow_up_date"] > today and r["status"] not in CLOSED),
                      key=lambda r: r["follow_up_date"])
    print(f"Due on or before {today}: {len(hits)}")
    for r in hits:
        print(f"  DUE  {r['follow_up_date']}  {r['company']} - {r['role']}  [{r['status']}]  {r['next_action']}  ({r['contact']})")
    for r in upcoming:
        print(f"  next {r['follow_up_date']}  {r['company']} - {r['role']}  [{r['status']}]")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "upsert":
        upsert(sys.argv[2], sys.argv[3:])
    elif cmd == "followed-up":
        followed_up(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else dt.date.today().isoformat())
    elif cmd == "summary":
        summary(sys.argv[2] if len(sys.argv) > 2 else dt.date.today().isoformat())
    elif cmd == "due":
        due(sys.argv[2] if len(sys.argv) > 2 else dt.date.today().isoformat())
    else:
        _, rows = load()
        for r in rows:
            print(r["job_id"], r["status"], r["follow_up_date"], sep=" | ")
