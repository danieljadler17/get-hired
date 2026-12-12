---
name: review
description: Senior-recruiter read-through and proofread of a tailored resume and cover letter before sending, with up to three fix-and-re-skim rounds. Use when someone runs /get-hired:review or asks whether an application is ready to send.
argument-hint: "[job_id]"
---

# get-hired: review

Five steps. About 10-15 minutes.

## Rules for the whole command
- Professional tone. **No emojis.** Ask **one question at a time**. Start each message with "Review, step N of 5: <name>".
- Data folder = the data folder the user chose when enabling get-hired (its data folder setting); ask once if it is not set. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder. Read `profile.yaml`, `preferences.yaml`, `jobs/<job_id>.md`, `jobs/<job_id>.yaml`, `.resume.yaml`, `.cover.yaml`, and the built PDFs in `applications/<job_id>/` (extract their text).
- Which job: the argument, else the tracker row with status `tailoring`, else ask. If the resume or letter isn't built yet, point to `/get-hired:resume` or `/get-hired:cover-letter`.
- Honesty wins: a fix that needs a skill, number, title or date the profile doesn't hold is **Rejected**, never applied.

## Step 1 of 5: 10-second skim
Act as a senior recruiter at the hiring company who has 10 seconds per resume. Skim the resume PDF text as it would appear, then the letter, looking for reasons to say no. Note what lands in the first 10 seconds (headline, first bullets, titles, dates).

## Step 2 of 5: Red flags
List the top 3 red flags, worst first. For each: the flag, a proposed fix, and an integrity tag: **Keep** (honest as is), **Soften** (honest with weaker wording), **Drop** (remove the line), or **Rejected** (would need fabrication). Then the green flags in one or two lines. Ask the user which fixes to apply, one question.

## Step 3 of 5: Fix and re-skim
Apply the approved fixes to the `.resume.yaml` / `.cover.yaml`, rebuild both files per the plugin's `rules/documents.md`, and skim again. Up to 3 rounds. Stop at "good fit, likely interview", or when only fabrication would close the remaining gap, and say which. Record each round under `recruiter_rescreen` in the resume yaml (pass number, result, remaining red flags).

## Step 4 of 5: Proofread
Check, and fix anything that fails:
- every number, date, title and employer matches profile.yaml exactly; no `retired_metrics`;
- every `profile.honesty_notes` and `profile.rules` line respected; nothing from `do_not_claim`;
- spelling, grammar, tense (past for finished work, present for ongoing), consistent date format;
- the resume and letter don't repeat the same sentences; posting keywords covered at least once in exact wording where honest;
- both PDFs are exactly 1 page; file names follow `preferences`; the contact line is the same on both and matches the job location;
- the company name and role are spelled exactly as in the posting.
Report only what was fixed.

## Step 5 of 5: Ready
Tracker: `status=ready_to_send`. Set the job yaml status. Report in a few lines: final verdict from the re-skim, remaining red flags (for interview prep), the file paths, then point to `/get-hired:submit`.
