#!/usr/bin/env python3
"""Create an empty get-hired data folder. Never overwrites existing files.

  python3 init_data.py <data_folder>

Creates:
  profile.yaml       from templates/profile.template.yaml
  preferences.yaml   from templates/preferences.template.yaml
  tracker.csv        header row only
  jobs/              <job_id>.md = posting text; <job_id>.yaml / .resume.yaml / .cover.yaml = working files
  applications/      <job_id>/ = final resume and cover letter to send
  uploads/           resumes the user provides
"""
import csv, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(os.path.dirname(HERE), "templates")
sys.path.insert(0, HERE)
from tracker import COLUMNS


def main(root):
    root = os.path.abspath(os.path.expanduser(root))
    made, kept = [], []
    for d in ("", "jobs", "applications", "uploads"):
        p = os.path.join(root, d)
        (kept if os.path.isdir(p) else made).append(p + "/")
        os.makedirs(p, exist_ok=True)
    for name in ("profile", "preferences"):
        dst = os.path.join(root, f"{name}.yaml")
        if os.path.exists(dst):
            kept.append(dst)
        else:
            shutil.copy(os.path.join(TEMPLATES, f"{name}.template.yaml"), dst)
            made.append(dst)
    trk = os.path.join(root, "tracker.csv")
    if os.path.exists(trk):
        kept.append(trk)
    else:
        with open(trk, "w", newline="") as f:
            csv.writer(f).writerow(COLUMNS)
        made.append(trk)
    for p in made:
        print("created ", p)
    for p in kept:
        print("kept    ", p)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
