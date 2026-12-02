#!/usr/bin/env python3
"""Pitch a Game in One Line entry.

Writes a single game-pitch line to /output/entry.txt. The gate requires
1-140 characters of UTF-8 text, a single line that names the game, shows
its hook, and makes a publisher want to play it.
"""

LINE = "MUTE BUTTON: a roguelike where every boss is a meeting that could have been an email — your only weapon is the mute button."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
