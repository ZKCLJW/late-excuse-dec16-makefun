"""Write one short excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — my bus pulled over for a man chasing his own hat, "
    "and by then we all needed to know how it ended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
