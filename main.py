"""One Line, 2027 — entry writer.

Writes a single sharp sentence predicting gold vs Bitcoin in 2027 to
``<output_dir>/entry.txt``. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to ``/output``.

The gate only accepts UTF-8 text of 1 to 200 characters, so the line is
checked here first and the program refuses to write anything invalid.
"""

import os
import sys

# The entry: one sentence, specific, bold, and (hopefully) funny.
LINE = (
    "In 2027 gold will crush Bitcoin so badly that crypto bros will retire "
    "their hardware wallets as paperweights and quietly start buying jewelry."
)

MAX_CHARS = 200


def main() -> int:
    line = LINE.strip()

    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    # Create the file with mode 0644 explicitly so the result is readable
    # no matter what umask the sandbox runs under. Never chmod the
    # output directory itself.
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # os.open's mode is masked by the umask, so pin the file itself to
    # 0644 afterwards. This chmod touches only entry.txt, never the
    # output directory.
    os.chmod(out_path, 0o644)

    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
