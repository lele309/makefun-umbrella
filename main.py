from pathlib import Path

LINE = "In my defence, you opened me indoors, pointed me at a bus, and the wind simply accepted the invitation before I could resign."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
