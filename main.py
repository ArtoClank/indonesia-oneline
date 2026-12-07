# indonesia: one-line entry for "Indonesia in One Line".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "Indonesia: where 'five minutes' means an hour, the traffic is a lifestyle, and the food makes it all worth it."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
