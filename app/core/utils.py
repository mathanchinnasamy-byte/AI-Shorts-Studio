from pathlib import Path


def ensure_directory(path):
    Path(path).mkdir(parents=True, exist_ok=True)


def safe_filename(name):

    return "".join(
        c for c in name
        if c.isalnum() or c in (" ", "_", "-")
    ).strip()