"""Roast Your Wi-Fi: a one-line roast of a router that only works
when nobody needs it. Writes the roast to /output/entry.txt and
echoes it to stdout.
"""

import os


ROAST = (
    "My Wi-Fi shows full bars in the kitchen and dies the moment "
    "I sit down to trade \u2014 it held my $1,400 ETH long hostage "
    "for eleven minutes, then blamed the microwave."
)


def target_path():
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def save_roast(destination):
    """Persist the roast exactly as written: no trailing newline,
    no extra whitespace, so the file is byte-identical every run."""
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ROAST)


def main():
    destination = target_path()
    save_roast(destination)
    print(ROAST)


if __name__ == "__main__":
    main()
