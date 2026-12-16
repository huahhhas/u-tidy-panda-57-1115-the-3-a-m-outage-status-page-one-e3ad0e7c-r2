"""The 3 A.M. Outage Status Page: one calm line (<=140 chars)."""
import os

LINE = (
    "3 a.m. status: production is down, your data is safe, and we're "
    "awake, caffeinated, and politely threatening the server back to life."
)

assert 1 <= len(LINE) <= 140, len(LINE)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
