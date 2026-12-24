import os

MESSAGE = (
    "Ho ho ho \u2014 the elves addressed it to the house next door, but I read "
    "your list, kid. This one is better anyway. Consider it a bonus."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")

if __name__ == "__main__":
    main()
