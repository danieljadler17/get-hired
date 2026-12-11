---
name: apply
description: Run the whole get-hired process on one job posting - score, resume, cover letter, review, submit - pausing only where the user decides, and resuming from the next unfinished step. Use when someone runs /get-hired:apply, pastes a posting and asks to apply, or wants to continue an application in progress.
argument-hint: "[posting text, link, file, or job_id to resume]"
---

# get-hired: apply

Runs the other get-hired commands in order. It adds no logic of its own: each stage follows that command's skill exactly, so the rules stay in one place.

| Stage | Skill to follow | Tracker status when done |
|---|---|---|
| 1 of 5: score | `get-hired:score` | deciding, then tailoring (apply) or skipped |
| 2 of 5: resume | `get-hired:resume` | tailoring |
| 3 of 5: cover letter | `get-hired:cover-letter` | tailoring |
| 4 of 5: review | `get-hired:review` | ready_to_send |
| 5 of 5: submit | `get-hired:submit` | applied |

## Rules
- Professional tone. **No emojis.** Ask **one question at a time**.
- Open every message with the progress line "Apply, N of 5: <stage>", plus the stage's own step when inside it (e.g. "Apply, 2 of 5: resume, step 3 of 6").
- Load each stage's skill with the Skill tool (e.g. `get-hired:resume`) and follow it in full. Pass the job_id along.
- If `profile.yaml` is missing or setup is unfinished, stop and point to `/get-hired:setup`.

## Where to start
- **A new posting** (text, link or file): start at stage 1.
- **A job_id, or a posting already in `jobs/`:** read its tracker status and resume:
  - deciding -> ask "apply or skip?" (end of stage 1)
  - tailoring, no `.resume.yaml` or resume not built -> stage 2
  - tailoring, resume built, no cover letter built -> stage 3
  - tailoring, both built -> stage 4
  - ready_to_send -> stage 5
  - applied or later -> say so, and offer `/get-hired:tracker`
  Say in one line where it is resuming and why.

## Checkpoints (the only pauses)
1. After scoring: "Apply or skip?" and the gut reaction. On skip, stop.
2. Resume: the line-by-line review of each role, and the header/skills check.
3. Cover letter: the paragraph review.
4. Review: which red-flag fixes to apply.
5. Submit: route if unclear, email or form answers review, then "Did you submit it?"
Everything else runs without asking. The user may stop at any checkpoint; the next `/get-hired:apply <job_id>` resumes there.

## End
After stage 5, one closing message: verdict and scores, files sent, route, date applied, follow-up date, and `/get-hired:tracker` for what's next.
