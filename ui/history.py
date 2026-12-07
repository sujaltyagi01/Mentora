"""Saves finished reports as JSON files in the local history/ folder."""

import json
import uuid
from datetime import datetime
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "history"
REQUIRED = {"topic", "created", "status", "result", "references"}


def save(run: dict):
    FOLDER.mkdir(exist_ok=True)
    name = f"{datetime.now():%Y%m%d-%H%M%S}-{uuid.uuid4().hex[:6]}.json"
    (FOLDER / name).write_text(
        json.dumps(run, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def load_all() -> list:
    """Newest first. Damaged or unrelated files are skipped."""
    items = []
    for path in sorted(FOLDER.glob("*.json"), reverse=True):
        try:
            run = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(run, dict) and REQUIRED <= run.keys():
            items.append((path.name, run))
    return items


def delete(name: str):
    (FOLDER / Path(name).name).unlink(missing_ok=True)