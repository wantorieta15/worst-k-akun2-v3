import json
import os
import sys


class EntryText:
    """Holds the exact one-line excuse text."""

    BEAT_SETUP = 'Ravi reads my k aloud at standup, 9:47 a.m. "Motion carried."'
    BEAT_VOTE = "All 41 vote it our motto."
    BEAT_PUNCH = "HR files it as Exhibit C in my review."

    @classmethod
    def compose(cls):
        return " ".join((cls.BEAT_SETUP, cls.BEAT_VOTE, cls.BEAT_PUNCH))


class EntryWriter:
    """Writes the entry text to the output directory."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    def output_path(self):
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        os.makedirs(self.out_dir, exist_ok=True)
        path = self.output_path()
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        return path


class EntryRunner:
    """Builds the entry and writes it, then reports the result."""

    def __init__(self):
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        self.writer = EntryWriter(out_dir)

    def run(self):
        text = EntryText.compose()
        path = self.writer.write(text)
        print(json.dumps({"entry_path": path, "chars": len(text)}))
        return 0


def main():
    return EntryRunner().run()


if __name__ == "__main__":
    sys.exit(main())
