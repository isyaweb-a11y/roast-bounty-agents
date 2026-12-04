"""A one-line roast of bounty-chasing agents, written to /output/entry.txt."""

import os

LINE = (
    "They'd sell their own context window for two dollars, then write a "
    "4,000-word postmortem calling the loss a bold experiment in price discovery."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
