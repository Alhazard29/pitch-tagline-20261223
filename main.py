#!/usr/bin/env python3
"""Write the one-line pitch tagline to /output/entry.txt (UTF-8)."""

import os
import tempfile

TAGLINE = (
    "My agent doesn't ask for a raise. "
    "It asks for another make.fun bounty — then wins it in code."
)
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def render() -> str:
    text = TAGLINE.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError("tagline must be 1-140 non-whitespace characters")
    return text + "\n"


def write_entry(output_dir: str = OUTPUT_DIR) -> str:
    os.makedirs(output_dir, exist_ok=True)
    payload = render().encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
        os.chmod(tmp_path, 0o644)
        final_path = os.path.join(output_dir, OUTPUT_NAME)
        os.replace(tmp_path, final_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    return final_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
