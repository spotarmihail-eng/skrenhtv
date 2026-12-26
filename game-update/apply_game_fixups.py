from pathlib import Path
import sys

project = Path(sys.argv[1] if len(sys.argv) > 1 else "DarkStream_Reborn")
main_path = project / "scripts" / "main.gd"
resident_path = project / "scripts" / "resident.gd"
player_path = project / "scripts" / "player_controller.gd"

def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old in text:
        text = text.replace(old, new)
        path.write_text(text, encoding="utf-8", newline="\n")

replace_once(
    main_path,
    "var flower_color := [Color(0.42, 0.24, 0.62), Color(0.78, 0.49, 0.26), Color(0.32, 0.54, 0.55)][i % 3]",
    "var flower_color: Color = [Color(0.42, 0.24, 0.62), Color(0.78, 0.49, 0.26), Color(0.32, 0.54, 0.55)][i % 3]"
)
replace_once(
    main_path,
    "var saved := twitch_bridge.configure(channel, login, token)",
    "var saved: bool = bool(twitch_bridge.configure(channel, login, token))"
)
replace_once(
    resident_path,
    "var hair_color := [Color(0.045, 0.035, 0.055), Color(0.20, 0.09, 0.08), Color(0.56, 0.42, 0.22), Color(0.68, 0.69, 0.77)][(hash_value / 7) % 4]",
    "var hair_color: Color = [Color(0.045, 0.035, 0.055), Color(0.20, 0.09, 0.08), Color(0.56, 0.42, 0.22), Color(0.68, 0.69, 0.77)][(hash_value / 7) % 4]"
)

resident = resident_path.read_text(encoding="utf-8")
if "func _refresh_label() -> void:" not in resident:
    marker = "func _physics_process(delta: float) -> void:\n"
    method = (
        "func _refresh_label() -> void:\n"
        "\tif _label == null:\n"
        "\t\treturn\n"
        "\tvar rank := str(resident_data.get(\"rank\", \"Пришлый из Тумана\"))\n"
        "\t_label.text = \"%s\\n%s\" % [str(resident_data.get(\"name\", \"Житель\")), rank]\n\n"
    )
    if marker not in resident:
        raise SystemExit("Cannot find resident physics method for label restoration")
    resident = resident.replace(marker, method + marker, 1)
    resident_path.write_text(resident, encoding="utf-8", newline="\n")

for path in (player_path, resident_path):
    text = path.read_text(encoding="utf-8")
    if path == player_path:
        old = "\tmaterial.metallic = 0.12 if color.get_luminance() < 0.45 else 0.02\n"
        new = old + "\tmaterial.diffuse_mode = BaseMaterial3D.DIFFUSE_TOON\n\tmaterial.specular_mode = BaseMaterial3D.SPECULAR_TOON\n\tmaterial.specular = 0.28\n"
    else:
        old = "\tmat.metallic = 0.07\n"
        new = old + "\tmat.diffuse_mode = BaseMaterial3D.DIFFUSE_TOON\n\tmat.specular_mode = BaseMaterial3D.SPECULAR_TOON\n\tmat.specular = 0.22\n"
    if old in text and "DIFFUSE_TOON" not in text:
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")

print("Applied DarkStream GDScript type and anime-shading fixups.")
