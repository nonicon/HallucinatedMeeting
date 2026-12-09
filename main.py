"""The AI Runs Late — one original one-line excuse for arriving late.

This program emits a single original excuse into ``entry.txt`` in the
output directory — ``/output`` unless ``$MAKEFUN_OUTPUT_DIR`` points
somewhere else.

The excuse it writes:

    Sorry I'm late — I hallucinated a meeting with myself and attended it.

The run is fully deterministic and standard-library only: every
invocation produces the same fixed text, with no trailing newline, so
the output bytes never vary from run to run.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late — I hallucinated a meeting with myself and attended it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
