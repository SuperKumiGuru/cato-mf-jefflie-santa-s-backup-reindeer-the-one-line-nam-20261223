#!/usr/bin/env python3
# Entry: Deputy Dash — names Santa's backup reindeer (Dash, second-in-command)
import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Deputy Dash\n")
