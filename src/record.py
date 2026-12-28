"""Execute a single repository notebook and export only successful runs."""

import os
import re
import sys
from datetime import UTC, datetime
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def record():
    number = os.environ["SAMPLE"]
    if number not in ("01", "02", "03", "04"):
        raise ValueError("Unknown sample")
    mode = os.environ["PILOT_MODE"]
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if mode == "preview":
        os.environ["PILOT_MODE"] = "offline"
        os.environ.pop("OPENAI_API_KEY", None)
    elif not key or key == "DUMMY_REPLACE_ME":
        print("::notice::Skipped. Replace OPENAI_API_KEY in Actions secrets.")
        return
    if mode == "collect" and not re.fullmatch(r"batch_[a-zA-Z0-9_-]+", os.getenv("BATCH_ID", "")):
        raise ValueError("Collection requires the original batch ID")
    (path,) = Path("notebooks").glob(number + "-*.ipynb")
    book = nbformat.read(path, as_version=4)
    book.metadata.pilot.update(mode=mode, run_at=datetime.now(UTC).isoformat())
    NotebookClient(book, timeout=300, kernel_name="python3").execute()
    if mode in ("live", "collect"):
        book.metadata.pilot.kind = "result"
    serialized = nbformat.writes(book)
    if key and key in serialized:
        raise RuntimeError("Credential detected")
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        if mode in ("live", "collect"):
            if mode == "collect":
                status = book.cells[4].outputs[0].text
                if '"status": "completed"' not in status:
                    print("Batch is not complete. Check the artifact and collect again if pending.")
                else:
                    print("ready=yes", file=out)
            else:
                print("ready=yes", file=out)
        Path("artifacts").mkdir(exist_ok=True)
        (Path("artifacts") / path.name).write_text(serialized)
        print("saved=yes", file=out)


if __name__ == "__main__":
    try:
        record()
    except Exception as exc:  # noqa: BLE001 - never log provider error bodies
        sys.exit(f"Notebook failed ({type(exc).__name__}). Check key, mode, quota and sample.")
