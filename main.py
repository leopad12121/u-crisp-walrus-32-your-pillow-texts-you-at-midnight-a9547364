"""Emit the pillow's midnight text as entry.txt.

A long-suffering partner finally says its piece at
midnight. The wording is fixed; every run produces
the same bytes from the standard library alone.
"""

import os

# Three grievances in escalating order: the drool, the
# stolen cool side, and blame for 3 a.m. decisions.
OPENER = "We need to talk: you drooled through our anniversary, "
THEFT = "stole my cool side, and still blame me for "
BLAME = "your 3 a.m. life choices."
ENTRY_TEXT = OPENER + THEFT + BLAME  # 122 chars, cap 140


def runner_folder():
    """Directory the runner designated for outputs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = runner_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    # Round-trip verification: the cap is tight, and a
    # silently shortened text would fail the gate.
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT, "entry.txt does not hold the full text"
    print(f"midnight text sent: {len(saved)} characters")


if __name__ == "__main__":
    main()
