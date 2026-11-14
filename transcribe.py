"""Optional: rebuild the transcription CSV from the journal's Data S1 (needs openpyxl and
sources/peerj-12-17630-s001.xlsx, which is not distributed with this repository).
Values are written with repr(), so the CSV holds exactly what the spreadsheet stores."""
import csv
from pathlib import Path
import openpyxl

HERE = Path(__file__).resolve().parent
OUT = HERE / "PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm.csv"
ws = openpyxl.load_workbook(HERE / "sources" / "peerj-12-17630-s001.xlsx").active
rows = [r for r in ws.iter_rows(values_only=True) if r[0] is not None]
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    for r in rows:
        w.writerow([repr(v) if isinstance(v, float) else v for v in r])
print(f"wrote {OUT.name}: {len(rows) - 1} data rows, {len(rows[0])} columns")
