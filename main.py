"""Print one reply designed to end a heated group-chat argument."""

import os

MESSAGE = (
    "Official ruling: we pause, someone posts one photo of a potato, "
    "and whoever laughs first loses the argument."
)


def main() -> None:
    print(MESSAGE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
