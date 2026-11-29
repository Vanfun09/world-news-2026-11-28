"""Write a deterministic, self-contained 28 November news image."""
import hashlib
import os
from pathlib import Path
import shutil
import struct

ROOT = Path(__file__).resolve().parent
IMAGE = ROOT / "entry.png"
OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DESTINATION = OUTPUT / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1_024


def validate_image(data: bytes) -> None:
    if not data.startswith(bytes.fromhex("89504e470d0a1a0a")):
        raise ValueError("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB")
    if len(data) < 24:
        raise ValueError("entry.png is truncated before its dimensions")
    width, height = struct.unpack(">II", data[16:24])
    if width != MAX_SIDE or height != MAX_SIDE:
        raise ValueError("entry.png must be exactly 1024 by 1024 pixels")


def main() -> None:
    payload = IMAGE.read_bytes()
    validate_image(payload)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE, DESTINATION)
    if hashlib.sha256(DESTINATION.read_bytes()).digest() != hashlib.sha256(payload).digest():
        raise RuntimeError("output image changed while copying")


if __name__ == "__main__":
    main()
