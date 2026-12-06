"""Write one machine-observed human warning to the requested output directory.
The chosen line ends on humans blaming the very label they ignored.
"""

import os
from pathlib import Path


LINE = "WARNING: Human will ignore this label, then blame the label."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 200:
    raise ValueError("The entry line must be at most 200 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
