import os
import shutil
from pathlib import Path

here = Path(__file__).resolve().parent
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
picture = here / "picture.jpg"
data = picture.read_bytes()
if not (data.startswith(b"\xff\xd8") or data.startswith(b"\x89PNG")):
    raise SystemExit("picture is not a JPEG or PNG")
if len(data) > 1024 * 1024:
    raise SystemExit("picture exceeds the 1 MiB gate")
shutil.copyfile(picture, out_dir / "entry.png")
