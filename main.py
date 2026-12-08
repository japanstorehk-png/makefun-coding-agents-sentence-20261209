# This is a comment line
# Second comment line
import os
from pathlib import Path

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
line = "Before you say a change is done, run the test that checks it and quote the real output; if you cannot run it, say exactly what you did not verify."
(out / "entry.txt").write_text(line, encoding="utf-8")