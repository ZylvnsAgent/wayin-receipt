"""The Wayin Receipt: One Line the Scout Reads First.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = """\"At 6:10, 214 night-shift nurses leave by the side gate, nine minutes from the nearest coffee — the first cart parked there owns their breakfast.\"
89/100
96/100
41"""


def main():
    entry = ENTRY.strip()
    if not entry.startswith('"') or "/100" not in entry:
        print("warning: receipt shape unexpected")
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
