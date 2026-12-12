---
name: submit
description: Prepare a reviewed application for submission by email, online form or portal, or referral: file checklist, email draft or drafted form answers. The user always submits; then log it as applied with a follow-up date. Use when someone runs /get-hired:submit or is ready to send an application.
argument-hint: "[job_id]"
---

# get-hired: submit

Four steps. About 5-15 minutes.

## Rules for the whole command
- Professional tone. **No emojis.** Ask **one question at a time**. Start each message with "Submit, step N of 4: <name>".
- **The user submits every application themselves.** Never press Send or Submit, never fill in or submit a form on their behalf, never tick bot checks, never type passwords. Drafting is the limit.
- Data folder = the data folder the user chose when enabling get-hired (its data folder setting); ask once if it is not set. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder. Read `preferences.yaml`, `jobs/<job_id>.md`, `jobs/<job_id>.yaml`, and the files in `applications/<job_id>/`.
- Which job: the argument, else the tracker row with status `ready_to_send`, else ask. If the status is still `tailoring`, suggest `/get-hired:review` first (the user may skip it).
- Only use an email address the posting or the user gives. Never guess one.

## Step 1 of 4: How to apply
From the posting (and `apply_via` in the job yaml), identify the route: **email**, **online form or portal** (company careers site, Workday, Greenhouse, Lever, LinkedIn Easy Apply, etc.), or **referral / contact**. If unclear or several, ask which. Note any deadline. Save `apply_via` in the job yaml.

## Step 2 of 4: Prepare the package
A short checklist: which file goes where (default: the PDFs; Word only if the posting asks), file names, and any extras the posting asks for (transcript, portfolio, work sample, references). Flag anything missing that the user must find.

## Step 3 of 4: Route-specific help
**Email**
- To: the address from the posting. Subject: `preferences.email.subject` with Role filled in (default "Application: <Role> - <Name>"), or the subject format the posting asks for.
- Body: 3-4 formal sentences (role, one-line why, attachments named, thanks), plus the user's signature and contact line.
- Show it for review first. If `preferences.email.draft_in` is `gmail` and a Gmail connector is available, save it as a Gmail draft only after they approve. They attach the files and press Send.

**Online form or portal**
- Draft answers to the questions such forms usually ask, or that the user pastes in: why this company / role (from the cover letter, shorter), work authorization and sponsorship, location and relocation, notice period / earliest start, how they heard about the role, links (LinkedIn, portfolio).
- **Salary expectations and start date:** use `preferences.submit` defaults if set; otherwise leave them for the user and say so.
- Voluntary self-identification questions: leave to the user.
- They fill in and submit the form.

**Referral / contact**
- Draft a short note to the contact (who they are, the role, one line of fit, ask for a referral or a forward), for the user to send.

## Step 4 of 4: Confirm sent
Ask: "Did you submit it?" Only on a yes:
update `tracker.csv` per the plugin's `rules/tracker.md` (**Upsert**, then the **Applied** rule): status = applied, date_applied = today, applied_via = the route, materials_sent = the files, contact = the address or contact.
The follow-up date is set automatically (`preferences.tracker.follow_up_business_days`, default 10, skipping weekends and listed holidays). Mirror status, applied_date, follow_up_date and next_action in the job yaml. Report the follow-up date and point to `/get-hired:tracker`.
If not yet: leave status `ready_to_send` and say they can run `/get-hired:submit` again once it's sent.
