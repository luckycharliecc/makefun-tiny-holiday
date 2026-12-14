import os


def get_line():
    parts = [
        "Third Coat Day:",
        "photograph your outgrown outfit in three sizes,",
        "then give the smallest coat",
        "to whoever still fits it.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
