---
name: resume
description: Tailor a one-page ATS resume for a scored job posting from the user's profile.yaml, review it with them, and build the Word and PDF files. Use when someone runs /get-hired:resume or wants a resume tailored to a job.
argument-hint: "[job_id]"
---

# get-hired: resume

Six steps. About 30-40 minutes including the user's review.

## Rules for the whole command
- Professional tone. **No emojis.** Ask **one question at a time**. Start each message with "Resume, step N of 6: <name>".
- Data folder = the data folder the user chose when enabling get-hired (its data folder setting); ask once if it is not set. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder. Read `profile.yaml`, `preferences.yaml`, `jobs/<job_id>.md`, `jobs/<job_id>.yaml` and the plugin's `rules/tailoring.yaml`. `preferences.resume` and `preferences.template` win over tailoring.yaml defaults.
- Which job: the argument, else the tracker row with status `tailoring` or `deciding`, else ask. The job yaml must have verdict apply or stretch; if not scored yet, run `/get-hired:score` first.
- **Honesty (never break):** only profile items with status confirmed or on_cv; every line lists its profile ids under `src`; dates and metrics exactly as in profile.yaml; never claim `do_not_claim` items or a keyword with no evidence; apply every `profile.rules` and `profile.honesty_notes` line; never upgrade a verb beyond what the profile says (contributed -> led); never borrow a title the user hasn't held. If only fabrication would close a gap, say so.
- Working file: `jobs/<job_id>.resume.yaml`, shaped like the plugin's `templates/resume.template.yaml`. Save after every step.

## Step 1 of 6: Keyword map
From the posting and `axis_a.screens_for`, list 10-15 keywords a recruiter or ATS will look for (role nouns, tools, sectors, deliverables). Mark each **covered** (profile evidence), **adjacent** (honest reframe, say which profile ids) or **gap** (not claimed). Save under `keyword_coverage`. Show the user the gaps in one line; no question needed unless a gap looks wrong.

## Step 2 of 6: Pick the bullets
1. Rank profile bullets by how many top screen items they serve (required x2, preferred x1).
2. Keep within `preferences.resume.max_bullets` (default: 5 for the current role, 1-2 for others). Merging two confirmed bullets from the same role into one line is allowed.
3. Order bullets by the posting's #1 screen item first, not by chronology.
4. Leave out roles older than `preferences.resume.earliest_year` unless they serve a screen item. Course projects go under Education, never Experience.
5. Record everything not used under `left_out` with a one-line reason.

## Step 3 of 6: Write the bullets
1. Formula = `preferences.resume.bullet_formula`, default: **[2-3 word outcome] + [the posting's own duty wording, near-verbatim when honest] + "by" [how: tools, scale, numbers, names]**. Lead with the punch; keep it concise. Map each bullet to one keyword from step 1 first.
2. The outcome must be one the profile supports.
3. Show **one role at a time** as a numbered list. Ask: "Which lines would you like changed? Reply with numbers, or 'all good'."
4. For a line they want changed, give alternative versions (count per `preferences.working_style.review_mode`, default 3), each honest and different in angle. Save their pick.
5. Any fact they correct goes back to profile.yaml (`honesty_notes` or the bullet) in the same turn.

## Step 4 of 6: Headline, education, skills
- **Header:** name; headline "<role noun>, <sector> | <2-3 strengths>", using the posting's role noun only if the user's work honestly fits it, and respecting `preferences.resume.headline_terms`; contact line from `profile.basics.contact_variants` by job location (ask if unclear, never mix).
- **Summary:** per `preferences.resume.summary` (default include; `skip_when_cover_letter` -> `include: false`). If included: 3 sentences, about 60 words.
- **Education:** only `preferences.resume.education_fields` (default degree, school, dates, GPA, honours). No coursework.
- **Skills:** 2-3 short lines of hard skills not already obvious from the bullets. Only skills with evidence; basic-level only as "(basic)" and only if the posting asks. No soft skills.
- No citizenship line unless `preferences.resume.citizenship_line` is true.
Show the header, headline and skills lines for a yes or a fix.

## Step 5 of 6: Integrity check
For every line ask: would the user explain it comfortably in an interview, and would a reference agree? Mark Keep / Soften / Drop and fix the Soften and Drop lines. Recount `keyword_coverage` (covered vs not_claimed) and note where each gap goes (cover letter, work sample, interview prep). Mention only lines you changed.

## Step 6 of 6: Build it
1. `output_name` = `preferences.resume.file_name` with Company and Role filled in (default `Last_First_Resume_<Company>_<Role>`, no spaces).
2. Build `applications/<job_id>/<output_name>.docx` and `.pdf` exactly as the plugin's `rules/documents.md` (Resume) describes, then count the PDF pages.
3. It must be 1 page. If 2 pages, cut in this order and rebuild: education detail, older-role bullets, the weakest current-role bullet. Never shrink the font below 10 pt.
4. Tracker: `status=tailoring`, `application_folder=applications/<job_id>/`. Report: the PDF path, page count, keywords covered vs not claimed, then point to `/get-hired:cover-letter`.
