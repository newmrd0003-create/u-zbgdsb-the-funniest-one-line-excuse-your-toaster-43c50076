"""The Funniest One-Line Excuse Your Toaster Gave — make.fun entry.

Writes one line of English (160 characters or fewer), in the
toaster's own first-person voice, to /output/entry.txt, as the
competition harness requires. Pure standard library.
"""

import os

# Final line: a specific toaster with a specific grudge (three years
# of an unemptied crumb tray), confession first, punchline — the
# charcoal slice as a resignation letter — in the back half.
LINE = (
    "Yes, I blackened it: after three years of you never emptying "
    "my crumb tray, consider this charcoal slice my resignation letter."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
