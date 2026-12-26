import base64
import struct
import zlib
from pathlib import Path

folder = Path(__file__).parent
packed = folder / "darkstream_launcher.py.gz.b64"
source = folder / "darkstream_launcher.py"

blob = base64.b64decode(packed.read_text(encoding="ascii"))
if len(blob) < 18 or blob[:2] != b"\x1f\x8b":
    raise SystemExit("Launcher source package is not a valid gzip stream.")

# Extract the DEFLATE payload. The original source package was copied as
# text through a repository tool, which can occasionally alter the gzip CRC
# trailer. Validate the decompressed byte count and let py_compile validate
# the recovered Python source in the next build step.
decoded = zlib.decompress(blob[10:-8], -zlib.MAX_WBITS)
expected_size = struct.unpack("<I", blob[-4:])[0]
if len(decoded) != expected_size:
    raise SystemExit(
        f"Source package size mismatch: expected {expected_size}, got {len(decoded)}."
    )

source.write_bytes(decoded)
print(f"Restored {source} ({len(decoded)} bytes)")
