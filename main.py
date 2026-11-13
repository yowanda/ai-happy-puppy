"""ai-happy-01 entry: copy the bundled image to /output/entry.png.

The entry image lives next to this file as entry.png. The program copies
it byte for byte to /output/entry.png, creating /output first when needed.

Deterministic: the output is an exact copy of the input, so two runs
produce byte-identical files. Standard library only, no network access.
No image is generated or modified here; the artwork ships as entry.png.
"""

import os
import shutil

SOURCE_NAME = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
