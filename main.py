import os

TEXT = "$57.85 - SOL breaks below the $58.50 support tested twice this week after a -14% slide; sellers push the low to $57.85 before dip buyers step in."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
