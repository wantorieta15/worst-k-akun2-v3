import json
import os
import sys


ENTRY = (
    'Ravi reads my k aloud at standup, 9:47 a.m. "Motion carried." '
    "All 41 vote it our motto. "
    "HR files it as Exhibit C in my review."
)


def build_entry():
    return ENTRY


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    entry = build_entry()
    path = write_entry(entry)
    print(json.dumps({"entry_path": path, "chars": len(entry)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
