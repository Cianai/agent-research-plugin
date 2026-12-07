#!/usr/bin/env python3
"""Syncs design-system/venues/ai-lab-research into ~/.config/paperbanana/venues/ai-lab-research."""
import pathlib, shutil

SRC = pathlib.Path(__file__).resolve().parent.parent / "venues" / "ai-lab-research"
DST = pathlib.Path.home() / ".config" / "paperbanana" / "venues" / "ai-lab-research"
DST.mkdir(parents=True, exist_ok=True)
for item in SRC.iterdir():
    if item.is_file():
        shutil.copy2(item, DST / item.name)
print(f"Synced {SRC} -> {DST}")
