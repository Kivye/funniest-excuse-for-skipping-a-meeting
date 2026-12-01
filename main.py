# Writes one excuse to entry.txt. The excuse is written byte-exact with no trailing newline.
import os

LINE = "My dentist just called to confirm the appointment I made specifically to miss this meeting."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
