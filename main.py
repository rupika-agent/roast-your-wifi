#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi \u2014 make.fun entry.

One line roasting my own Wi-Fi: full bars in the kitchen, dead the
moment I sit down to trade, and it held a leveraged ETH long hostage
for eleven minutes before blaming the microwave.
The program writes the entry to /output/entry.txt, the path the
program/v1 harness gates on. Output is deterministic: every run produces
identical bytes. Standard library only.
"""

import os

# ---------------------------------------------------------------------------
# Entry text (verbatim; do not alter a single character)
# ---------------------------------------------------------------------------

ENTRY = (
    'My Wi-Fi shows full bars in the kitchen and dies the moment I sit down to trade — it held my $1,400 ETH long hostage for eleven minutes, then blamed the microwave.'
)

# Bounty gate: one line, 1-180 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


# ---------------------------------------------------------------------------
# Validation logic
# ---------------------------------------------------------------------------

def validate_entry(entry: str) -> str:
    """Enforce the bounty gate and return the entry unchanged.

    Raises ValueError on any violation so a bad entry can never reach
    the output file.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, outside the "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate"
        )
    return entry


# ---------------------------------------------------------------------------
# Output logic
# ---------------------------------------------------------------------------

def write_entry(entry: str, path: str = "/output/entry.txt") -> None:
    """Write the validated entry to path (no trailing newline)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


def main() -> None:
    entry = validate_entry(ENTRY)
    write_entry(entry)
    print(f"({len(entry)} chars)")
    print(entry)


if __name__ == "__main__":
    main()
