"""Write the winning one-liner to /output/entry.txt.

Creates /output when it does not exist yet, and falls back to
entry.txt in the current directory when /output cannot be written.
Only the Python standard library is used.
"""

import os

ENTRY = (
    "Mom texted 'Dinner at 6, bring wine' to Dad's ex instead of Dad; "
    "she arrived at 6 with wine and his old sweater."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
