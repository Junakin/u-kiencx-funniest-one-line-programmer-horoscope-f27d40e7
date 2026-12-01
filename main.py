from pathlib import Path

TEXT = "Virgo: a stranger from your past returns this week; git blame will name him, and it will be you in March at 2 a.m."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
