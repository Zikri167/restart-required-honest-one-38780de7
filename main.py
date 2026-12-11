import os
from pathlib import Path

LINE = "Restart required to install updates. I could've stopped you at tab 1, but watched 40 unsaved tabs, seats held to 0:07, tab 38's code hunt, and 12 filled fields — rebooting at Pay, to 'Sold out.'"

def main():
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_env:
        out_dir = Path(out_env)
    elif Path("/output").exists() and os.access("/output", os.W_OK):
        out_dir = Path("/output")
    else:
        out_dir = Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
