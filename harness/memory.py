"""Durable memory notes: plain markdown files the agent reads at start
and appends to as it works. No database, no embeddings — with a 4M
context the notes can simply be loaded whole."""
import pathlib, datetime

class Memory:
    def __init__(self, directory="memory"):
        self.dir = pathlib.Path(directory)
        self.dir.mkdir(exist_ok=True)
        self.file = self.dir / "notes.md"

    def load(self):
        return self.file.read_text() if self.file.exists() else ""

    def remember(self, note):
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        with self.file.open("a") as f:
            f.write(f"- [{stamp}] {note}\n")
        return "saved"
