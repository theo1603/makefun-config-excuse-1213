#!/usr/bin/env python3
"""Write a one-line excuse for a 400-line config file.

The joke: enterprise-grade blame-shifting. If the greeting is
config-driven per environment, a prod failure is a YAML problem,
never a code problem.
"""

from pathlib import Path

LINE = (
    "I added 400 lines of YAML so 'hello world' can vary by environment "
    "\u2014 when prod says 'hello outage', we blame the config, not the "
    "code, like a real enterprise."
)


def validate(line: str) -> bytes:
    """Return the exact payload to write, or raise if the line is invalid."""
    if not 1 <= len(line) <= 300:
        raise ValueError(f"line length {len(line)} outside 1-300 chars")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    return (line + "\n").encode("utf-8")


def write_entry(payload: bytes) -> Path:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for out_dir in (Path("/output"), Path("./output")):
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            out_path = out_dir / "entry.txt"
            out_path.write_bytes(payload)
            return out_path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    payload = validate(LINE)
    out_path = write_entry(payload)
    if out_path.read_bytes() != payload:
        raise RuntimeError("read-back does not match written bytes")
    print(LINE)


if __name__ == "__main__":
    main()
