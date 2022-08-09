from pathlib import Path

from src.main import add_entry, load_entries, list_entries


def test_add_and_load(tmp_path: Path) -> None:
    db = tmp_path / "orbitindex.txt"
    add_entry(db, "first note", ["idea"])
    add_entry(db, "second note", [])

    lines = load_entries(db)
    assert "first note #idea" in lines
    assert "second note" in lines



def test_list_filters_by_tag(capsys, tmp_path):
    db = tmp_path / "orbitindex.txt"
    add_entry(db, "keep this", ["keep"])
    add_entry(db, "drop this", ["other"])

    list_entries(db, "keep")
    out, _ = capsys.readouterr()
    assert "keep this" in out
    assert "drop this" not in out
