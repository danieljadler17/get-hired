---
name: tracker
description: Check the job application tracker - follow-ups due, pipeline by status, stuck applications - draft follow-up notes, and record news such as interviews, rejections or offers. Use when someone runs /get-hired:tracker, says "check my tracker", or reports news about an application.
argument-hint: "[news, e.g. 'Acme invited me to interview']"
---

# get-hired: tracker

Four steps. About 5 minutes.

## Rules for the whole command
- Professional tone. **No emojis.** Ask **one question at a time**.
- Data folder = the data folder the user chose when enabling get-hired (its data folder setting); ask once if it is not set. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder. Read and edit `tracker.csv` following the plugin's `rules/tracker.md` (columns, statuses, operations, business days). "Today" is today in `preferences.working_style.timezone`.
- The user sends every follow-up themselves. Draft only.
- If the user's message is news about an application, go straight to step 4.

## Step 1 of 4: What's due
Apply the **Due** operation. Lead with every open application whose follow-up date has arrived: company, role, status, next action. Then the upcoming dates in one short list. If nothing is due, say so in one line.

## Step 2 of 4: Pipeline at a glance
Apply the **Summary** operation. One line of counts by status. Flag anything stuck in deciding, tailoring or ready_to_send for more than 7 days, with the command that moves it on (`/get-hired:resume`, `/get-hired:review`, `/get-hired:submit`), or offer to mark it withdrawn.

## Step 3 of 4: Follow-ups
For each due application, offer a short, polite follow-up note (3-4 sentences: the role and date applied, continued interest with one specific line, an offer to share anything else) addressed to the `contact` in the tracker. Ask one at a time whether to draft it. If Gmail is connected and `preferences.email.draft_in` is gmail, offer to save it as a draft.
After the user confirms they sent it: apply the **Follow-up sent** operation (counts it and sets the next follow-up date, skipping weekends and listed holidays).
After 2 follow-ups with no reply, suggest marking it `withdrawn` (the user decides).

## Step 4 of 4: Updates
When the user reports news, update the row (**Upsert**) and mirror it in `jobs/<job_id>.yaml`:
- **Interview:** `status=interview`, `next_action="Interview <date/time>"`, `follow_up_date=<interview date>`. List the `interview_questions` from the job yaml and the remaining red flags from `recruiter_rescreen`, as prep.
- **Rejection:** `status=rejected`, clear `follow_up_date`. One line of acknowledgement; if it came with feedback, save it in `notes`.
- **Offer:** `status=offer`, `next_action="Decide by <date>"`. Remind them of their must-haves and pay floor from `preferences.yaml` to compare against.
- **Withdrawn / no longer interested:** `status=withdrawn`, clear `follow_up_date`.
Confirm the change in one line.
