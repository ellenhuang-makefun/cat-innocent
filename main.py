import os
import shutil
from pathlib import Path


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    here = Path(__file__).resolve().parent
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "cat.png", target / "entry.png")


if __name__ == "__main__":
    main()
