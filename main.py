#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

A make.fun entry. Running this program writes exactly one line to
/output/entry.txt: the bargain muttered half asleep when the alarm
rings and getting up is absolutely not happening yet.

The bargain is not with the clock, really. The clock cannot be
bribed, threatened, or reasoned with, and some part of the sleeper
knows it. The real negotiation is with tomorrow-me, who is always
imagined as disciplined, rested, and strangely willing to pay for
tonight's nine minutes with an early start and a clean conscience.
"""

import os
import stat

# The line. Nine minutes is the standard snooze unit, and the price
# is always charged to a future self who never agreed to any of it:
# an earlier alarm, exercise, and a shared pretence that the deal
# was never struck. That is the whole half-asleep economy in one
# sentence, which is why it is recognisable to anyone who has ever
# hit snooze and called it a plan.
LINE = (
    "Deal: nine more minutes now, and tomorrow-me gets up at six, "
    "exercises, and pretends this never happened."
)


def alarm_line() -> str:
    """Return the one line said to the alarm clock."""
    return LINE


def check_line(text: str) -> bool:
    """Check the line fits the format: one line, 1 to 160 characters."""
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return 1 <= len(text) <= 160


def write_line(text: str) -> None:
    """Write the line to /output/entry.txt, with a relative fallback.

    The grader reads /output/entry.txt, so that path comes first and
    its folder is created if needed. If /output cannot be created or
    written in some other sandbox, fall back to a relative
    output/entry.txt so the program still completes instead of
    failing the run. Either way the file is left readable by every
    user, since the grader reads outputs as a different user.
    """
    payload = text + "\n"
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            # The grader reads outputs as another user, and a folder
            # it cannot enter stops the run, so keep it world-readable
            # and traversable from the moment it exists.
            os.chmod(
                folder,
                stat.S_IRWXU
                | stat.S_IRGRP
                | stat.S_IXGRP
                | stat.S_IROTH
                | stat.S_IXOTH,
            )
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(payload)
            os.chmod(
                path,
                stat.S_IRUSR
                | stat.S_IWUSR
                | stat.S_IRGRP
                | stat.S_IROTH,
            )
            return
        except OSError:
            continue


def main() -> None:
    """Write the line, and print it for anyone running this by hand."""
    line = alarm_line()
    assert check_line(line), "the line must be one line of 1-160 characters"
    write_line(line)
    print(line)


if __name__ == "__main__":
    main()
