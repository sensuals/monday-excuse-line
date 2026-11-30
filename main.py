#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday. Nothing else goes in the entry.
"""

LINE = "My weekend self was fine-tuned on rest; Monday rolled me back to the base model."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
