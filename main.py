import os

# Call as of 2026-12-09 ~19:00 CST: SOL ~$60.46, 24h low $58.63,
# Dec 8 low $58.58, Dec 7 low $58.94, down ~14% in 7 days.
# $58.50 support was tested twice this week; a break below it
# puts the next 24h low at $57.85 before dip buyers step in.
TEXT = "$57.85 - SOL breaks below the $58.50 support tested twice this week after a -14% slide; sellers push the low to $57.85 before dip buyers step in."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
