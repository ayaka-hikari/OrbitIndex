from pathlib import Path

from src.main import add_entry, load_entries


def test_add_and_load(tmp_path: Path) -> None:
    db = tmp_path / "orbitindex.txt"
    add_entry(db, "first note", ["idea"])
    add_entry(db, "second note", [])

    lines = load_entries(db)
    assert "first note #idea" in lines
    assert "second note" in lines

