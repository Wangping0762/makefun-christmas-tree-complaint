"""Christmas morning, from the corner where the tree has been standing."""

import os

GRIEVANCE_PARTS = [
    "I held your crooked star and forty glass balls since December 1st,",
    "nobody refilled my water bowl,",
    "and somehow the cat gets credit for the tinsel.",
]
MAX_CHARS = 200


def build_line():
    line = " ".join(GRIEVANCE_PARTS)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line out of range")
    return line


def emit(text):
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    emit(build_line())
