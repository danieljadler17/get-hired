# get-hired

A Claude Code plugin for an honest, repeatable job application process. It builds a private profile from your resume, scores job postings for fit, tailors a one-page ATS resume and cover letter, and tracks follow-ups. Your personal data stays in your own folder, never in the plugin.

## Install

In Claude Code:

```
/plugin marketplace add danieljadler17/get-hired
/plugin install get-hired@get-hired
```

Or from your shell: `claude plugin marketplace add danieljadler17/get-hired` then `claude plugin install get-hired@get-hired`.

Then run `/get-hired:setup`.

Status: v0.1.0. All eight commands work end to end in testing; feedback welcome.

## Commands

| Command | What it does | Status |
|---|---|---|
| `/get-hired:setup` | Create your data folder, build your profile from your resume, review it with you, record what you want, recap | ready |
| `/get-hired:score` | Summarize and score a posting, apply / stretch / skip verdict | ready |
| `/get-hired:resume` | Tailor a one-page ATS resume (Word + PDF) | ready |
| `/get-hired:cover-letter` | Write a one-page cover letter (Word + PDF) | ready |
| `/get-hired:review` | Senior-recruiter read-through and proofread | ready |
| `/get-hired:submit` | Prepare the submission (email, online form or portal, referral); you send it | ready |
| `/get-hired:tracker` | Follow-ups due, pipeline by status, follow-up drafts, news updates | ready |
| `/get-hired:apply` | Run the whole process on one posting, resuming where you left off | ready |

## Your data folder

When you enable the plugin, it asks for a data folder (for example `~/get-hired-data`). Setup creates:

```
profile.yaml        your experience bank (every resume line comes from here)
preferences.yaml    what you want, dealbreakers, working style, formatting
tracker.csv         one row per application
jobs/               <job>.md posting text, plus working files
applications/       <job>/ final resume and cover letter to send
uploads/            resumes you provided
```

## Requirements

Python 3 with `pip install python-docx pyyaml`, plus LibreOffice and poppler (`pdfinfo`, `pdftotext`) for PDF export. On macOS: `brew install --cask libreoffice` and `brew install poppler`. LibreOffice does not need to be on your PATH; the scripts find the app.

## Principles

- Every resume line traces back to your profile. Rewording is fine; inventing skills, numbers or dates is not.
- If only fabrication would close a gap, get-hired says so.
- You review everything and send every application yourself.

## License

MIT
