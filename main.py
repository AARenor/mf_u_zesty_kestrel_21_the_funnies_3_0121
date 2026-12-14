"""Write one short late excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "A heron had claimed the car park as a river, so I waited on the kerb "
    "until he was finished with it."
)


def output_directory() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    if "OUTPUT_DIR" in os.environ:
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
