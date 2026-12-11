"""Shared helpers: find the user's data folder and load preferences.yaml."""
import os, yaml


def data_root(yaml_path=None):
    """Data folder = $JOB_PIPELINE_HOME, else the folder above jobs/<file>, else cwd."""
    env = os.environ.get("JOB_PIPELINE_HOME")
    if env:
        return os.path.abspath(os.path.expanduser(env))
    if yaml_path:
        d = os.path.dirname(os.path.abspath(yaml_path))
        if os.path.basename(d) == "jobs":
            return os.path.dirname(d)
    return os.getcwd()


def resolve(path, root):
    return path if os.path.isabs(path) else os.path.join(root, path)


def prefs(root):
    p = os.path.join(root, "preferences.yaml")
    return (yaml.safe_load(open(p)) or {}) if os.path.exists(p) else {}


def look(root, kind, defaults):
    """preferences.template.<kind> merged over defaults."""
    out = dict(defaults)
    out.update(((prefs(root).get("template") or {}).get(kind) or {}))
    return out


def pdf_pages(pdf):
    import subprocess
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    pages = [l.split()[-1] for l in info.splitlines() if l.startswith("Pages:")]
    return pages[0] if pages else "?"


def soffice():
    """Path to LibreOffice's soffice: PATH first, then the usual app locations."""
    import shutil
    found = shutil.which("soffice") or shutil.which("libreoffice")
    if found:
        return found
    for p in ("/Applications/LibreOffice.app/Contents/MacOS/soffice",
              os.path.expanduser("~/Applications/LibreOffice.app/Contents/MacOS/soffice"),
              r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
              "/usr/bin/soffice", "/usr/local/bin/soffice", "/opt/homebrew/bin/soffice"):
        if os.path.exists(p):
            return p
    raise SystemExit("LibreOffice not found. Install it (macOS: brew install --cask libreoffice) "
                     "or put soffice on PATH. The .docx was still saved.")
