"""One Line Late to Work entry: writes one excuse line."""
from pathlib import Path

LINE = "My alarm worked perfectly; it was my bed that filed an appeal and won."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    main()
