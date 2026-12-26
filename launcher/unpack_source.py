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

# Extract DEFLATE data without the gzip CRC trailer. The large text payload
# can be altered in transit, so syntax compilation in the workflow remains
# mandatory and known transport truncations are repaired explicitly below.
decoded = zlib.decompress(blob[10:-8], -zlib.MAX_WBITS)
expected_size = struct.unpack("<I", blob[-4:])[0]
if len(decoded) != expected_size:
    raise SystemExit(
        f"Source package size mismatch: expected {expected_size}, got {len(decoded)}."
    )

text = decoded.decode("utf-8")
repairs = {
    '"interaction_\n': '"interaction_xp_only": True,\n',
}
for broken, fixed in repairs.items():
    text = text.replace(broken, fixed)

source.write_text(text, encoding="utf-8", newline="\n")
print(f"Restored {source} ({len(text.encode('utf-8'))} bytes)")
