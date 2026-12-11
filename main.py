"""Write the fridge-at-3-a.m. entry image to the resolved output path.

The image lives beside this script as asset.png; it is copied verbatim
(binary copy) to wherever the environment or caller asks for it.
"""

import os
import shutil
import sys
from pathlib import Path


def resolve_output() -> Path:
    """Pick the output path: env vars first, then CLI arg, then default."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir).expanduser() / "entry.png"

    output_path = os.environ.get("OUTPUT_PATH", "").strip()
    if output_path:
        return Path(output_path).expanduser()

    if len(sys.argv) > 1 and sys.argv[1].strip():
        arg = Path(sys.argv[1]).expanduser()
        if arg.is_dir():
            return arg / "entry.png"
        return arg

    return Path("/output/entry.png")


def main() -> None:
    asset = Path(__file__).resolve().parent / "asset.png"
    destination = resolve_output()
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(asset, destination)


if __name__ == "__main__":
    main()
