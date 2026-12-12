# Data folder layout

Everything about the user lives in their data folder (`${user_config.data_folder}`), never inside the plugin.

```
profile.yaml        experience bank; every resume line comes from here
preferences.yaml    targets, wants, dealbreakers, working style, formatting
tracker.csv         one row per posting (see rules/tracker.md)
jobs/               <job_id>.md = posting text; <job_id>.yaml, .resume.yaml, .cover.yaml = working files
applications/       <job_id>/ = final resume and cover letter to send
uploads/            resumes the user provided
```

## Create it (setup step 1)

Never overwrite an existing file or folder. For each item that is missing:
- create the folders `jobs/`, `applications/`, `uploads/`;
- copy `templates/profile.template.yaml` to `profile.yaml` and `templates/preferences.template.yaml` to `preferences.yaml` (from the plugin's own folder, `${CLAUDE_PLUGIN_ROOT}/templates/`);
- create `tracker.csv` with only the header row from `rules/tracker.md`.
Report what was created and what already existed.
