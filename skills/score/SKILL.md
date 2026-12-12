---
name: score
description: Summarize and score one job posting for fit (can you get it, do you want it), give an apply / stretch / skip verdict, and log it in the tracker. Use when someone runs /get-hired:score, pastes a job posting, or asks whether a job is a good fit.
argument-hint: "[posting text, link or file]"
---

# get-hired: score

Six steps. About 15 minutes per posting.

## Rules for the whole command
- Professional tone. **No emojis.** Ask **one question at a time**.
- Start each message with "Score, step N of 6: <name>" when the step needs the user; otherwise run the steps through and report once at the end.
- Data folder = the data folder the user chose when enabling get-hired (its data folder setting); ask once if it is not set. Plugin files (`rules/`, `templates/`) are in the plugin's own folder, two levels above this skill's folder. Read `profile.yaml`, `preferences.yaml`, and the plugin's `rules/rubric.yaml` before scoring. `preferences.yaml` wins over the rubric defaults.
- If `profile.yaml` is missing or has no experience entries, stop and suggest `/get-hired:setup` first.
- Evidence comes only from profile.yaml items with status confirmed or on_cv. Never count a skill the profile doesn't show, and never stretch experience years.
- Write in the user's timezone (`preferences.working_style.timezone`).

## Step 1 of 6: Posting in
1. Get the posting from the argument or ask for it: pasted text, a link (fetch the page text), or a file.
2. job_id = `<company>-<role>` in kebab case. If it already exists in `jobs/`, ask whether to re-score or stop.
3. Save `jobs/<job_id>.md`: a short header (company, role, location, source URL or "pasted", date saved), then the full posting text unchanged.

## Step 2 of 6: Summary
Create `jobs/<job_id>.yaml` from the plugin's `templates/job.template.yaml`. Fill: company, role, source, location, pay (or "not stated"), apply_via, contact_block, `posting_summary` (3-4 plain lines on what the job really is), and `requirements` (required, assets, eligibility).

## Step 3 of 6: Dealbreakers
Run every knockout in rubric.yaml Step 0 against preferences.yaml:
- industry or role family in `targets.*.not_targeted` -> hard
- `knockout_settings.restrictive_covenants` (non-compete, non-solicit) -> as set on each
- experience: required years vs `knockout_settings.experience_summary` and `experience_gap_rule` (default: a short gap is a red flag, not a score cut)
- language, location / work mode / authorization, credentials, central tools the profile lists as basic or `do_not_claim`
Record each as `{result: clear | risk | hard, note}` under `knockouts`.

## Step 4 of 6: Can you get it (0-100)
Act as a senior recruiter at this company.
1. List the 5-7 things the posting screens for first, each marked required or preferred.
2. Rate each against the profile: 2 = direct evidence, 1 = adjacent or honest reframe, 0 = none. Cite the profile ids.
3. Score = points / max x 100, with required x2 and preferred x1. Band per rubric (strong 75+, workable 55+, weak).
4. Top 3 red flags, worst first, each with a fix and an integrity tag (Keep / Soften / Drop / Rejected). Then the green flags.
Save under `axis_a`.

## Step 5 of 6: Do you want it (0-100)
Rate each factor in `preferences.wants` 0-2 using its own descriptions and what the posting says. Unknown = 1, and add it to `interview_questions`. Score = sum(weight x rating) / sum(weight x 2) x 100. Band per rubric (wants_it 70+, maybe 50+, poor_fit). Apply the must-have rule. Save under `axis_b`.

## Step 6 of 6: Verdict
1. Verdict per rubric.yaml and `preferences.verdict_overrides`: apply, stretch or skip. If only fabrication would close a gap, it is skip. Save `verdict` and `verdict_reason`.
2. Log it in `tracker.csv` per the plugin's `rules/tracker.md` (upsert): company, role, location, source, date_scored = today, fit_can_get = "<A> <band>", fit_wants = "<B> <band>", verdict, status = deciding, job_file = jobs/<job_id>.yaml.
3. Report in one short message:
   - the verdict and both scores, in one line;
   - the 3-4 line summary;
   - any risk or hard dealbreaker;
   - the worst red flag and its fix;
   - pay, if stated.
4. Ask one question: "Apply or skip?"
5. After they answer, ask for a one-line gut reaction and save it with `role_family`, `industry`, `what_drew_them`, `what_put_them_off` under `direction`. If they react to an industry or role family ("not for me", "this is exactly it"), add it to `preferences.targets` with today's date and the posting as source.
6. On skip: tracker `status=skipped`, set the job yaml status, done. On apply: tracker `status=tailoring` and point to `/get-hired:resume`.
7. Every fifth scored posting while `desires.target_roles` is undecided: look across `jobs/*.yaml` for role families that scored high on both axes and got positive reactions, and suggest them as targets (the user confirms before saving).
