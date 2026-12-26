import os
from pathlib import Path


entry_path = Path(__file__).resolve().with_name("entry.txt")
raw_entry = entry_path.read_text(encoding="utf-8")
entry = raw_entry.removesuffix("\n").removesuffix("\r")

assert entry and "\n" not in entry and "\r" not in entry, "entry.txt must contain exactly one non-empty line"
assert len(entry) <= 140, "entry.txt must be at most 140 characters"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
print(len(entry))
