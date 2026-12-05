# Halloween goes sideways when the reaper clocks out early.
import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("October 31, 2031: Death finally gets the night off, so every costume becomes permanent—starting with the guy dressed as a black hole.\n")
