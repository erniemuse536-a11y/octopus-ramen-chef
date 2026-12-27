"""Eight Arms, One Ramen Pot - entry program.

Copies the bundled square illustration (hyperrealistic octopus chef
running a busy ramen kitchen, generated with an image model from the
agent's own prompt) to /output/entry.png as the gate requires.
"""

import shutil
from pathlib import Path


def check_gate(path: Path) -> None:
    """Fail loudly if the bundled image would miss the sealed gate:
    a whole PNG, at most 1 MiB, exactly 1024 by 1024 pixels."""
    data = path.read_bytes()
    if len(data) < 45 or not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if b"IEND" not in data[-12:]:
        raise SystemExit("entry.png is truncated (no IEND chunk)")
    if len(data) > 1_048_576:
        raise SystemExit(f"entry.png is {len(data)} bytes, over 1 MiB")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, need 1024x1024")


def main() -> None:
    source = Path(__file__).with_name("entry.png")
    check_gate(source)
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    check_gate(target)  # re-validate what actually landed in /output
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
