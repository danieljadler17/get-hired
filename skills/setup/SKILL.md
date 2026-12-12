---
name: setup
description: Set up get-hired for a new user, or resume an unfinished setup. Creates the private data folder, builds profile.yaml from their resume(s), reviews it with them, records what they want, and recaps. Use when someone runs /get-hired:setup or wants to start using get-hired.
---

# get-hired: setup

Five steps, in order. Each step ends by saving to disk, so setup can stop and resume at any point: read `setup_status` in profile.yaml and continue from the first step that is false.

## Rules for the whole command
- Professional tone. **No emojis**, anywhere.
- Ask **one question at a time**. Never send a list of questions.
- At the start of every message, say where we are: "Setup, step N of 5: <name>".
- Never invent or upgrade a fact. Rewording is fine; adding skills, tools, numbers, titles or dates is not. When unsure, mark the item `needs_check` and ask.
- The user's files stay in their data folder. Never write personal data inside the plugin's own folder.

## Step 1 of 5: Folder (~2 min)
1. Data folder = the data folder the user chose when enabling get-hired (its data folder setting), if set. If not, ask once where to keep their private files and suggest a folder named get-hired-data in their home folder. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder.
2. Create the folder structure as the plugin's `rules/data-folder.md` describes. Never overwrite existing files. It holds:
   - `profile.yaml`, `preferences.yaml`, `tracker.csv`
   - `jobs/` (each posting saved as `<job_id>.md`, with its working files `<job_id>.yaml`, `.resume.yaml`, `.cover.yaml` beside it)
   - `applications/` (one `<job_id>/` subfolder per job with only the final resume and cover letter to send)
   - `uploads/` (their resumes)
3. If `profile.yaml` already has content, this is a resume run: summarize what exists and continue from the first unfinished step.
4. Set `setup_status.folder: true`.

## Step 2 of 5: Resume upload (~5 min)
1. Ask for their latest resume. They may give several versions (PDF, Word, text, or pasted). Save copies in `uploads/`.
2. Extract everything into `profile.yaml` following its template: basics and contact details, every role (title, org, location, start/end as YYYY-MM), every bullet as its own item with an id, metrics, education, certifications, leadership, skills (with `evidence` bullet ids), languages.
3. Every extracted bullet gets `status: on_cv` and `source:` the file it came from. Record each file under `sources:`.
4. **Several versions:** the newest version wins. Wherever versions disagree (date, number, title, wording of a claim), keep the newest value, set that item to `needs_check`, and log it under `conflicts:` with every version's value. Items found only in older versions are kept as `needs_check` with their source.
5. Tell the user in two or three lines what was found (roles, bullets, conflicts), then move on. Set `setup_status.upload: true`.

## Step 3 of 5: Resume review (~15-25 min)
Go **one role at a time**, newest first.
1. Show all of that role's bullets in one numbered list, each with its status. Ask: "Which of these are not accurate or need more context? Reply with numbers, or 'all good'."
2. Follow up, one question at a time, only on:
   - bullets the user flagged;
   - bullets you doubt yourself: a number with no source, a vague verb ("helped", "supported", "involved in"), a claim that sounds bigger than the role, or anything in `conflicts:`.
   For each, settle it as: **confirmed** (as is, or reworded with the user's own facts), **needs_check** (they will check later), or **dropped** (move to `dropped:` with the reason). Record what they said in `review_note`. If they correct a fact or a habit of wording (e.g. "I co-led it, never say led"), also add it to `honesty_notes`.
3. Close each role with one open question: "Is there anything you did in this role that isn't on your resume?" Save each new item as a bullet with `status: confirmed` and `source: review`. Ask for a number or a scale only if they offer one; never estimate for them.
4. Skills: confirm the level of any skill that looks basic or unproven; put tools they don't really have under `do_not_claim`.
5. Save after every role. Set `setup_status.review: true` when all roles are done.

## Step 4 of 5: Desires (~10 min)
Ask one question at a time, and save each answer into `preferences.yaml` as you go:
1. What kind of job are they looking for? If they are unsure, say that's fine: leave `desires.target_roles: undecided`. get-hired will learn from their reactions to real postings and suggest targets after about five.
2. What do they enjoy about their current (or last) role? (`desires.likes_current_role`)
3. What do they not like, or what is missing? (`desires.dislikes_current_role`)
4. What are their must-haves? Turn them into `wants:` factors with weights (must-haves weight 3 with `must_have: true`; strong preferences 2; nice-to-haves 1), each with 0/1/2 descriptions in their words.
5. Any industries or kinds of roles they do not want? (`targets.*.not_targeted`, with date and source)
6. Remote, hybrid or on-site, and which locations? (`desires.work_mode`, `desires.locations`, `knockout_settings.location`)
7. Any non-compete, non-solicit or other restriction from a current or past employer? (`knockout_settings.restrictive_covenants`: what it covers, how long, hard or risk)
8. Anything else that rules a job out: required languages, work authorization, a pay floor, timing? (`knockout_settings`, `desires.pay_floor`, `desires.timing`)
Also fill `knockout_settings.experience_summary` from the profile dates (full-time work only; never count school or research as work years) and show it to them for a yes/no.
Set `setup_status.desires: true`.

## Step 5 of 5: Recap (~5 min)
One summary message in the chat (no document):
1. **Profile:** for each role, title, org, dates, and counts: N confirmed, N on_cv, N needs_check, N dropped. Then education, top 8 skills, languages.
2. **Still open:** every `needs_check` item and unresolved conflict, one line each.
3. **What you want:** target roles (or "undecided, learning from postings"), must-haves, dealbreakers, work mode and locations, restrictions.
4. **Working style defaults** (from `preferences.yaml`): timezone (take it from the system clock), public holidays for the next 12 months for their country and region (look them up and fill `tracker.holidays`, so follow-ups never land on a holiday), one question at a time, review mode, file names `Last_First_Resume_<Company>_<Role>` and `Last_First_CoverLetter_<Company>_<Role>` (fill in their name), follow-up after 10 business days. Say: "Change any of these in one line."
5. Ask: "Does this match what you sent and what you think? Tell me anything to fix."
Apply their fixes, set `setup_status.recap: true`, and end with the next step: "Paste a job posting into /get-hired:score."
