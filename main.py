"""One Line Late to Work: one line to /output/entry.txt."""
import os

LINE = "My alarm worked perfectly; it was my bed that filed an appeal and won."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
