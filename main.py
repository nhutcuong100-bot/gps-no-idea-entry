import os

# GPS voice, one line: the device quits outright and leaves
# directions to the next voice the driver hears — their own, asking a stranger.
LINE = "I am done helping. The next voice giving you directions will be your own, asking a stranger."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
