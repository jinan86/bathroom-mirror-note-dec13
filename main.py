"""Write one bathroom-mirror sticky note to /output/entry.txt."""

import os

NOTE = (
    "Emergency cake behind the oat milk. "
    "Today counts as an emergency — I checked. Love you x"
)


def main() -> None:
    if not 1 <= len(NOTE) <= 140:
        raise ValueError("note must be between 1 and 140 characters")
    if not NOTE.strip():
        raise ValueError("note must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
