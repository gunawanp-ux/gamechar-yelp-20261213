import os

ENTRY = "★☆☆☆☆ — Loots every corpse, skips every cutscene about my dead wife, then blames me for dying to the boss he charged in unhealed."

print(ENTRY)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
