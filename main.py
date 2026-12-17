"""Cron Job Confessions: one 140-character excuse (113 chars used)."""

import os

LINE = (
    "Sorry, I typed * * * * * for 'monthly,' so your one report got "
    "43,199 siblings — all posing for the family photo."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
