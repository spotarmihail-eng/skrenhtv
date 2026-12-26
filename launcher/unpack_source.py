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

decoded = zlib.decompress(blob[10:-8], -zlib.MAX_WBITS)
expected_size = struct.unpack("<I", blob[-4:])[0]
if len(decoded) != expected_size:
    raise SystemExit(
        f"Source package size mismatch: expected {expected_size}, got {len(decoded)}."
    )

text = decoded.decode("utf-8")
text = text.replace('"interaction_\nn_only": True,\n', '"interaction_xp_only": True,\n')
lines = []
for line in text.splitlines():
    if "Уровень растёт только от автономных встреч жителей" in line:
        lines.append('            ("Уровень растёт только от автономных встреч жителей", "interaction_xp_only", True, "Чат, донаты и действия Создателя не дают этот опыт."),')
    elif line.lstrip().startswith('n_only", True, "Чат, донаты и действия Создателя'):
        continue
    elif 'self._check(left, "Опыт за встречи и взаимодействия жителей"' in line:
        lines.append('        self._check(left, "Опыт за встречи и взаимодействия жителей", "interaction_xp_only", True)')
    elif line.lstrip().startswith('xp_only", True)'):
        continue
    else:
        lines.append(line)
text = "\n".join(lines) + "\n"

source.write_text(text, encoding="utf-8", newline="\n")
print(f"Restored {source} ({len(text.encode('utf-8'))} bytes)")
