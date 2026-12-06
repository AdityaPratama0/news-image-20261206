import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
WIDTH, HEIGHT = 1024, 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"

here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "entry.png")
output_dir = (
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)

with open(source, "rb") as handle:
    data = handle.read()

if len(data) > MAX_BYTES:
    sys.exit(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} byte limit")
if len(data) < 33:
    sys.exit(f"entry.png is {len(data)} bytes, too short to hold a PNG header")
if data[:8] != SIGNATURE:
    sys.exit("entry.png does not begin with the PNG signature")
if data[12:16] != b"IHDR":
    sys.exit("entry.png has no IHDR chunk where the PNG header should be")

width, height = struct.unpack(">II", data[16:24])
if (width, height) != (WIDTH, HEIGHT):
    sys.exit(f"entry.png is {width}x{height}, expected {WIDTH}x{HEIGHT}")

os.makedirs(output_dir, exist_ok=True)
destination = os.path.join(output_dir, "entry.png")
if os.path.exists(destination):
    print(f"{destination} already existed, overwriting it", file=sys.stderr)

with open(destination, "wb") as handle:
    handle.write(data)

with open(destination, "rb") as handle:
    copied = handle.read()

source_sha = hashlib.sha256(data).hexdigest()
output_sha = hashlib.sha256(copied).hexdigest()
print(f"source sha256: {source_sha}")
print(f"output sha256: {output_sha}")
print(f"identical: {'yes' if copied == data else 'no'}")
if copied != data:
    sys.exit(1)

print(f"wrote {len(data)} bytes to {destination}")
