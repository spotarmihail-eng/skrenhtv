import base64
import gzip
from pathlib import Path

folder = Path(__file__).parent
packed = folder / "darkstream_launcher.py.gz.b64"
source = folder / "darkstream_launcher.py"
source.write_bytes(gzip.decompress(base64.b64decode(packed.read_text(encoding="ascii"))))
print(f"Restored {source}")
