#!/usr/bin/env python3
"""Apply explicit GDScript types required by Godot 4.3 static inference."""
from pathlib import Path

path = Path("build/source/DarkStream_Reborn/scripts/main.gd")
text = path.read_text(encoding="utf-8")
replacements = {
    "\tvar boss_defeated := SaveManager.state.get(\"defeated_bosses\", []).has(floor_index)":
    "\tvar boss_defeated: bool = bool(SaveManager.state.get(\"defeated_bosses\", []).has(floor_index))",
    "\t\tvar x := ruin_column_x[i % ruin_column_x.size()]":
    "\t\tvar x: float = float(ruin_column_x[i % ruin_column_x.size()])",
    "\t\tvar season_name := seasons[clampi(int(SaveManager.state.get(\"season_index\", 0)), 0, 3)]":
    "\t\tvar season_name: String = str(seasons[clampi(int(SaveManager.state.get(\"season_index\", 0)), 0, 3)])",
    "\t\tvar dist := player.global_position.distance_to(resident.global_position)":
    "\t\tvar dist: float = player.global_position.distance_to((resident as Node3D).global_position)",
    "\tvar distance := player.global_position.distance_to(boss.global_position)":
    "\tvar distance: float = player.global_position.distance_to(boss.global_position)",
    "\t\tvar sent := twitch_bridge.send_chat_message(message)":
    "\t\tvar sent: bool = bool(twitch_bridge.send_chat_message(message))",
}
for old, new in replacements.items():
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one occurrence of {old!r}, found {count}")
    text = text.replace(old, new, 1)
path.write_text(text, encoding="utf-8")
print(f"Applied {len(replacements)} explicit-type fixes to {path}")
