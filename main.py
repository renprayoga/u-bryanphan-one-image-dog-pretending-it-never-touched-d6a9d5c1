"""Copy the bundled entry image to /output/entry.png (program/v1)."""
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "entry.png"
dst = Path("/output/entry.png")
if not src.is_file() or src.stat().st_size == 0:
    raise SystemExit(f"bundled image missing or empty: {src}")
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, dst)
assert dst.stat().st_size == src.stat().st_size
