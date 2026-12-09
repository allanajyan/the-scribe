"""Create a consistent SQLite snapshot; run with the same data directory as the bot."""
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python backup_scribe.py DESTINATION_DIRECTORY")
    source = Path(os.getenv("SCRIBE_DATA_DIR", str(Path(__file__).resolve().parent))) / "scribe.sqlite3"
    if not source.is_file():
        raise SystemExit("Source database not found")
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    name = "scribe-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".sqlite3"
    target = dest / name
    fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        with sqlite3.connect(source.resolve().as_uri() + "?mode=ro", uri=True) as src, sqlite3.connect(target) as dst:
            src.backup(dst)
            if dst.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
                raise RuntimeError("Backup integrity check failed")
    except BaseException:
        target.unlink(missing_ok=True)
        raise
    print(target)

if __name__ == "__main__":
    main()
