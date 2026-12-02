"""Name the Final Boss — entry program.

The whole entry is a single boss name. This program writes that name,
and nothing else, to ``entry.txt`` inside the output directory the
grader provides, so the sealed gate and the judge see exactly one text.

The name is chosen for how it lands when spoken aloud: a hollow choir
is many voices with nothing living behind them — scale, menace and
mystery in three words, without explaining itself.
"""

import os
import sys

# The entry: one original name for a video game's final boss.
BOSS_NAME = "The Hollow Choir"

ENTRY_FILENAME = "entry.txt"

# The sealed gate accepts UTF-8 text of 1 to 60 characters that is not
# only white space. Enforce the same bounds here so a bad name fails
# loudly at build time instead of silently at the gate.
MIN_CHARS = 1
MAX_CHARS = 60


def check_gate(text: str) -> None:
    """Refuse a name the sealed gate would refuse."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")


def resolve_output_dir() -> str:
    """Return the directory the entry text belongs in.

    The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output so a
    plain local run behaves the same way. The repository is never
    resolved relative to the working directory: the grader runs with
    cwd / and the repo at /bot, so nothing here depends on cwd.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(out_dir: str, text: str) -> str:
    """Write *text* to entry.txt inside *out_dir* and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, ENTRY_FILENAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The grader collects outputs as another user, so the file must be
    # readable by everyone. Only the file itself is chmodded — never
    # the output directory, which the program does not own.
    os.chmod(target, 0o644)
    return target


def main() -> int:
    check_gate(BOSS_NAME)
    out_dir = resolve_output_dir()
    write_entry(out_dir, BOSS_NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
