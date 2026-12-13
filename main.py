# SPDX-License-Identifier: MIT
"""Lobby Roomba 429 — one-line excuse entry.

Writes the line to /output/entry.txt first (grader path), keeps a
best-effort local entry.txt copy, and falls back to the local file
when /output is unavailable.
"""

LINE = "I rate-limited hello world behind 400 lines of config; at 9 requests a minute it printed once and the lobby Roomba began returning 429s."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
