from pathlib import Path
import csv
import re

root = Path(__file__).resolve().parent
bib = (root / "referencias_verificadas.bib").read_text(encoding="utf-8")
entries = re.split(r"(?m)^@(?!comment|string|preamble)(\w+)\s*\{\s*([^,]+),", bib)
records = {entries[i + 1]: entries[i + 2] for i in range(1, len(entries), 3)}
assert len(records) == 139
with (root / "auditoria_bibliografica.csv").open(encoding="utf-8", newline="") as f:
    audit = list(csv.DictReader(f))
assert len(audit) == len(records) and {x["bib_key"] for x in audit} == set(records)
for x in audit:
    if x["doi"]:
        assert x["doi"].lower() in records[x["bib_key"]].lower(), x["bib_key"]
with (root / "auditoria_cruce_29.csv").open(encoding="utf-8", newline="") as f:
    cross = list(csv.DictReader(f))
assert {int(x["historical_reference"]) for x in cross} == set(range(95, 124))
for x in cross:
    if x["disposition"] == "Included":
        key = x["current_bib_key"]
        assert key in records and x["doi"].lower() in records[key].lower(), x["historical_reference"]
print("PASS: 139 bibliography entries, 29 historical references")
