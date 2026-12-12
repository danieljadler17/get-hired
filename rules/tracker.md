# Tracker rules: tracker.csv

`<data folder>/tracker.csv` has one row per job posting, including skipped ones. Edit it as a CSV file, keeping the header and quoting fields that contain commas. The job yaml (`jobs/<job_id>.yaml`) holds the detail; the tracker mirrors status, dates and next action.

## Columns (in this order)

`job_id, company, role, location, source, date_scored, fit_can_get, fit_wants, verdict, status, date_applied, applied_via, materials_sent, next_action, follow_up_date, contact, job_file, application_folder, notes, follow_ups_sent, last_updated`

If an existing tracker lacks a column, add it at the end with empty values.

## Status values

`scored, deciding, tailoring, ready_to_send, applied, interview, offer, rejected, withdrawn, skipped`
Closed statuses: `offer, rejected, withdrawn, skipped`. Refuse any other value.

## Operations

- **Upsert:** find the row by `job_id`; create it (all other fields empty) if missing; set the given fields; set `last_updated` to today. Never touch other rows.
- **Applied:** when status becomes `applied` and there is no `follow_up_date`: set `date_applied` (today if not given), `follow_up_date` = date_applied + N business days, and `next_action` "Follow up by email if no reply" if empty.
- **Follow-up sent:** add 1 to `follow_ups_sent`, set `follow_up_date` = today + N business days, `next_action` "Wait for reply", `last_updated` today.
- **Due:** open rows (status not closed) with a `follow_up_date` on or before today, then the upcoming ones sorted by date.
- **Summary:** counts by status; flag rows in `deciding`, `tailoring` or `ready_to_send` whose `last_updated` is more than 7 days ago as stuck.

## Business days

N = `preferences.tracker.follow_up_business_days` (default 10). Count forward one day at a time from the start date, skipping Saturdays, Sundays and every date in `preferences.tracker.holidays`. Holidays may be written with or without quotes; compare them as YYYY-MM-DD text. Example: 2026-12-11 plus 10 business days, with 2026-12-25 as a holiday, is 2026-12-28.

"Today" is today's date in `preferences.working_style.timezone`.
