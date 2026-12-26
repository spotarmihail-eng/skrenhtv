import base64
import gzip
from pathlib import Path

folder = Path(__file__).parent
encoded = folder / "patch_launcher.py.gz.b64"
target = folder / "patch_launcher.py"
data = base64.b64decode(encoded.read_text(encoding="ascii"))
source = gzip.decompress(data)
target.write_bytes(source)
print(f"Restored launcher patcher: {target} ({len(source)} bytes)")
