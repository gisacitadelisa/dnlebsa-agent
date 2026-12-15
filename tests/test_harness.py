import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "harness"))
from memory import Memory
from schedule import watch

def test_memory_roundtrip(tmp_path):
    m = Memory(str(tmp_path))
    assert m.load() == ""
    m.remember("deadline Dec 15")
    assert "deadline Dec 15" in m.load()

def test_watch_reports_only_on_change():
    values = iter(["a", "a", "b", "b", "c"])
    seen = []
    watch(lambda: next(values), seen.append, interval_seconds=0, rounds=5)
    assert seen == ["a", "b", "c"]
