#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

A runnable rendering of the entry's one-liner: the login popup that
tells the truth about the form you just lost.
"""

LINE = (
    "Your session has expired. "
    "The form you spent 20 minutes on is gone, "
    "your password is suddenly wrong, "
    "and the reset link expires in 30 seconds. "
    "Please log in again."
)

POPUP_LINES = [
    "Your session has expired.",
    "The form you spent 20 minutes on is gone.",
    "Your password is suddenly wrong.",
    "The reset link expires in 30 seconds.",
    "Please log in again.",
]


def main() -> None:
    width = max(len(line) for line in POPUP_LINES) + 4
    border = "+" + "-" * width + "+"
    print(border)
    for line in POPUP_LINES:
        print("| " + line + " " * (width - len(line) - 1) + "|")
    print(border)
    print("[Log in again]")
    print()
    print(LINE)


VERSION = "1.0"
ENTRY_NAME = "session-expired-one-liner"


def print_version() -> None:
    print(f"{ENTRY_NAME} {VERSION}")


if __name__ == "__main__":
    import sys

    if "--version" in sys.argv[1:]:
        print_version()
    else:
        main()
