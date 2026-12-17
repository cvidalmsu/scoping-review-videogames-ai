"""Summarise denominators by publication type from the consolidated corpus."""
import csv
from pathlib import Path

base = Path(__file__).resolve().parent
with (base / "corpus.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

groups = [
    ("all", lambda r: True),
    ("excluding_pure_secondary", lambda r: r["research_type"] != "Secondary"),
    ("primary_or_conceptual", lambda r: r["research_type"] == "Primary / conceptual"),
    ("pure_secondary", lambda r: r["research_type"] == "Secondary"),
    ("mixed", lambda r: r["research_type"] == "Mixed"),
    ("contextual_agenda", lambda r: r["research_type"] == "Contextual research agenda"),
]
output = []
for name, predicate in groups:
    selected = [r for r in rows if predicate(r)]
    row = {"group": name, "n": len(selected)}
    row.update({v: sum(v in r["VA"].split(",") for r in selected)
                for v in ("V1", "V2", "V3", "V4")})
    row["C4"] = sum("C4" in r["RC"].split(",") for r in selected)
    row["Q3_applicable"] = sum(r["Q3"] != "NA" for r in selected)
    row["Q3_NA"] = sum(r["Q3"] == "NA" for r in selected)
    output.append(row)
assert [r["n"] for r in output] == [119, 108, 105, 11, 2, 1]
assert [output[0][v] for v in ("V1", "V2", "V3", "V4", "C4", "Q3_applicable", "Q3_NA")] == [41, 74, 11, 45, 13, 107, 12]
assert all(output[0][v] == output[1][v] for v in ("V1", "V2", "V3", "V4"))
assert all(output[3][v] == 0 for v in ("V1", "V2", "V3", "V4", "Q3_applicable"))
assert sum(r["n"] for r in output[2:]) == output[0]["n"]
with (base / "resumen_denominadores.csv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(output[0]))
    writer.writeheader()
    writer.writerows(output)
print("PASS: publication-type denominators and original validation counts")
