"""Write the one polite office-microwave rule to /output/entry.txt.

Deterministic by design: no network, no randomness, no clock. The final
runs this twice and both outputs must be byte-identical and pass the
1-160 character gate, so the text is a fixed constant written verbatim
(no trailing newline, newline translation disabled).
"""

import os

ENTRY = (
    "Microwaving salmon after 11:30? Please introduce it by name first, "
    "so we can greet it properly all afternoon."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
