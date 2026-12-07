import os

# GPS voice, one line: a cheerful reroute right after a missed exit.
LINE = "You just missed the exit, but don't worry — in 200 metres, turn left into the car park of destiny, and I will pretend this was the plan all along."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
