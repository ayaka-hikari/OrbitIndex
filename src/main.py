import sys
from pathlib import Path


from .config import default_settings


settings = default_settings()
DEFAULT_DB_PATH = settings.db_path


def load_entries(db_path: Path) -> list[str]:
    if not db_path.exists():
        return []
    raw = db_path.read_text(encoding="utf-8")
    return [line for line in raw.splitlines() if line.strip()]


def save_entries(db_path: Path, entries: list[str]) -> None:
    if not entries:
        db_path.write_text("", encoding="utf-8")
        return
    db_path.write_text("\n".join(entries) + "\n", encoding="utf-8")


def add_entry(db_path: Path, text: str, tags: list[str]) -> None:
    tag_part = " ".join(f"#{t}" for t in tags)
    line = text if not tag_part else f"{text} {tag_part}"
    entries = load_entries(db_path)
    entries.append(line)
    save_entries(db_path, entries)


def list_entries(db_path: Path, tag_filter: str | None = None) -> None:
    entries = load_entries(db_path)
    for line in entries:
        if tag_filter and f"#{tag_filter}" not in line:
            continue
        print(line)


def usage() -> None:
    print("OrbitIndex - tiny project log")
    print("\nUsage:")
    print("  orbitindex add <text> [#tag ...]")
    print("  orbitindex list [tag]")


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]

    if not argv:
        usage()
        return 0

    command, *rest = argv
    db_path = DEFAULT_DB_PATH

    if command == "add":
        if not rest:
            print("Nothing to add.", file=sys.stderr)
            return 1
        text_parts = [part for part in rest if not part.startswith("#")]
        tag_parts = [part.lstrip("#") for part in rest if part.startswith("#")]
        add_entry(db_path, " ".join(text_parts), tag_parts)
        return 0

    if command == "list":
        tag = rest[0] if rest else None
        list_entries(db_path, tag)
        return 0

    usage()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

