#!/usr/bin/env python3
"""Apply explicit Godot 4.3 type annotations to the generated source tree."""

from pathlib import Path
import sys

target = Path(sys.argv[1] if len(sys.argv) > 1 else "DarkStream_Reborn/scripts/main.gd")
if not target.is_file():
    raise SystemExit(f"Source file not found: {target}")

source = target.read_text(encoding="utf-8")
replacements = [
    (
        'var boss_defeated := SaveManager.state.get("defeated_bosses", []).has(floor_index)',
        'var boss_defeated: bool = SaveManager.state.get("defeated_bosses", []).has(floor_index)',
    ),
    (
        'var x := ruin_column_x[i % ruin_column_x.size()]',
        'var x: float = float(ruin_column_x[i % ruin_column_x.size()])',
    ),
    (
        'var season_name := seasons[clampi(int(SaveManager.state.get("season_index", 0)), 0, 3)]',
        'var season_name: String = str(seasons[clampi(int(SaveManager.state.get("season_index", 0)), 0, 3)])',
    ),
    (
        'var dist := player.global_position.distance_to(resident.global_position)',
        'var dist: float = player.global_position.distance_to(resident.global_position)',
    ),
    (
        'var distance := player.global_position.distance_to(boss.global_position)',
        'var distance: float = player.global_position.distance_to(boss.global_position)',
    ),
    (
        'var sent := twitch_bridge.send_chat_message(message)',
        'var sent: bool = bool(twitch_bridge.send_chat_message(message))',
    ),
]

changed = 0
for old, new in replacements:
    if old in source:
        source = source.replace(old, new, 1)
        changed += 1
    elif new not in source:
        raise SystemExit(f"Expected GDScript declaration not found: {old}")

target.write_text(source, encoding="utf-8")
print(f"Godot type fixes applied or verified: {len(replacements)}; changed: {changed}")
