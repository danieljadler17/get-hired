# get-hired

**An honest, repeatable job application process for Claude Code.**

get-hired turns a job posting into a ready-to-send application: it scores the fit, tailors a one-page ATS-friendly resume and cover letter from your own verified experience, prepares the submission, and tracks follow-ups. Every line traces back to facts you have confirmed, so nothing is invented.

## Commands

| Command | What it does |
|---|---|
| `/get-hired:setup` | Creates your private data folder, builds your profile from your resume, reviews it with you, records what you want in a role, and recaps |
| `/get-hired:score` | Summarizes a posting and scores it on two axes, *can you get it* (a senior-recruiter screen) and *do you want it* (your own weighted priorities), with an apply / stretch / skip verdict |
| `/get-hired:resume` | Tailors a one-page ATS resume (Word and PDF), mirroring the posting's language where your experience honestly supports it |
| `/get-hired:cover-letter` | Writes a one-page cover letter around a specific company hook and your two strongest matches |
| `/get-hired:review` | Runs a senior-recruiter read-through and proofread, with up to three fix-and-re-skim rounds |
| `/get-hired:submit` | Prepares the submission for email, online forms and portals, or referrals; you always press Send |
| `/get-hired:tracker` | Shows follow-ups due and your pipeline, drafts follow-up notes, and records interviews, rejections and offers |
| `/get-hired:apply` | Runs the whole process on one posting and resumes where you left off |

## Install

**Claude Code**

```
/plugin marketplace add danieljadler17/get-hired
/plugin install get-hired@get-hired
```

or from your shell:

```
claude plugin marketplace add danieljadler17/get-hired
claude plugin install get-hired@get-hired
```

**Claude desktop app:** add the marketplace `danieljadler17/get-hired` under Customize > Plugins, then install **get-hired**.

Then run `/get-hired:setup`.

## Requirements

- Claude Code or the Claude desktop app, with the ability to create Word and PDF files (built in to Claude's file tools). get-hired ships no code of its own; Claude builds the documents from the format spec in `rules/documents.md`.

## Your data stays yours

When you enable the plugin, it asks for a data folder (for example `~/get-hired-data`). Everything about you lives there, never inside the plugin:

```
profile.yaml        your experience bank; every resume line comes from here
preferences.yaml    what you want, dealbreakers, working style, formatting
tracker.csv         one row per application
jobs/               <job>.md posting text, plus working files
applications/       <job>/ final resume and cover letter to send
uploads/            the resumes you provided
```

The plugin sends nothing on its own. It drafts emails and form answers, and you review and submit every application yourself.

## What it runs and connects to

- **No bundled code.** The plugin is instructions, rules and templates only (Markdown, YAML, JSON and one icon). Claude creates your data folder, builds the Word and PDF files and updates `tracker.csv` with its own file tools. Nothing collects telemetry.
- **Web pages you point it to.** To score a posting or research a company, Claude reads the posting link you give it and the company's public website.
- **Email, only if you ask.** If you connect Gmail and choose `draft_in: gmail`, Claude can save an application or follow-up email as a draft after you approve it. It never sends email or submits forms.
- **No other services.** The plugin has no MCP servers, no hooks and no background processes, and it never sends your profile anywhere.

See the full [Privacy policy](PRIVACY.md).

## How it stays honest

- Every resume and cover letter line cites the profile entries it came from.
- Rewording and emphasis are fine. Inventing skills, tools, numbers, titles or dates is not.
- Corrections you make are saved, so the same mistake is not repeated.
- If only fabrication would close a gap, get-hired says so instead of writing it.

## Repository layout

```
.claude-plugin/   plugin and marketplace manifests
skills/           one folder per command
rules/            fit rubric, tailoring rules, document format, tracker rules, data-folder layout
templates/        blank starter files for a new user
```

## Status

Version 0.1.0. Feedback and issues are welcome.

## License

MIT
