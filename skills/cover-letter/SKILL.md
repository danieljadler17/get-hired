---
name: cover-letter
description: Write a one-page cover letter for a scored job posting from the user's profile, review it with them paragraph by paragraph, and build the Word and PDF files. Use when someone runs /get-hired:cover-letter or wants a cover letter for a job.
argument-hint: "[job_id]"
---

# get-hired: cover-letter

Six steps. About 20-30 minutes including the user's review.

## Rules for the whole command
- Professional tone. **No emojis.** Ask **one question at a time**. Start each message with "Cover letter, step N of 6: <name>".
- Data folder = the data folder the user chose when enabling get-hired (its data folder setting); ask once if it is not set. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder. Read `profile.yaml`, `preferences.yaml`, `jobs/<job_id>.md`, `jobs/<job_id>.yaml`, `jobs/<job_id>.resume.yaml` (if it exists) and the `cover_letter` section of the plugin's `rules/tailoring.yaml`. `preferences.cover_letter` wins.
- Which job: the argument, else the tracker row with status `tailoring`, else ask.
- **Honesty:** facts only from profile.yaml items with status confirmed or on_cv; numbers exactly as written; apply `profile.rules` and `profile.honesty_notes`; say "partnered" or "contributed" where the work was shared. Every paragraph lists its profile ids under `src`.
- Working file: `jobs/<job_id>.cover.yaml`, shaped like the plugin's `templates/cover.template.yaml`. Save after every step.

## Step 1 of 6: Company research
1. From the posting and the company's own website (fetch it), find one specific hook: their strategy, mandate, portfolio, a product, or recent news that connects to the user's work. Note the source.
2. Look for a named hiring manager or team in the posting. If none is found, use "Dear <Company> Team," (or the team named in the posting). Never guess a name.
3. Recipient block: company name and address if the posting or site gives it; otherwise the company name only.

## Step 2 of 6: Pick the proof
Choose the **2 strongest skill matches**, tied to the top `axis_a.screens_for` items and, where honest, answering the worst red flag through depth of work (never by naming the gap). Pick one `profile.stories` item or bullet set for each. Use different angles or details from the resume, not the same sentences.

## Step 3 of 6: Write it
Formula = `preferences.cover_letter.formula`, default:
1. **Intro statement:** one sentence, the role plus the company hook. Never a generic "I am a ... interested in".
2. **Summary:** what they do now and what it taught them, then the pivot: "Now I want to ... Three things make me a strong fit for this role:"
3. **First** and 4. **Second:** each paragraph = Theme (one line) -> Context -> What I did (specific, from profile) -> Why it matters to them.
5. **Finally:** why this company, specific to the hook.
6. **Confident close:** fast learner, would welcome a conversation, attachments named (resume, plus anything the posting asks for).
Header and contact line match the resume. Date in the user's timezone. Sign-off "Sincerely," and their name.

## Step 4 of 6: Tone check
Check and fix before showing it:
- no gap or weakness line and no GPA, unless `preferences.cover_letter` says otherwise;
- leaving the current job is framed as moving toward something, never a complaint; never point at short tenure; never disparage clients or projects;
- no repeated phrases; "excited" at most once; varied sentence openings;
- register per `preferences.cover_letter.tone` (default formal, e.g. "I would welcome a conversation", not "I would love to");
- length within `preferences.cover_letter.words` (default 300-380 words).

## Step 5 of 6: Review
Show the whole letter with numbered paragraphs. Ask: "Which paragraphs would you like changed? Reply with numbers, or 'all good'." For each one named, give alternative versions (count per `preferences.working_style.review_mode`, default 3). Save their picks. Any fact they correct goes back to profile.yaml in the same turn.

## Step 6 of 6: Build it
1. `output_name` = `preferences.cover_letter.file_name` with Company and Role filled in (default `Last_First_CoverLetter_<Company>_<Role>`).
2. Build `applications/<job_id>/<output_name>.docx` and `.pdf` exactly as the plugin's `rules/documents.md` (Cover letter) describes, then count the PDF pages and the body words.
3. Must be 1 page. If not, tighten the longest paragraph and rebuild; never shrink the font.
4. Report the PDF path, page count and word count, then point to `/get-hired:review`.
