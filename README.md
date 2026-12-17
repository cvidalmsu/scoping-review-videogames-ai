# AI-Assisted Tools in the Video Game Development Process

Data accompanying the scoping review of publications from 2020–2025.

## Current corpus

The combined corpus contains **119 publications**. The retrospective audit of 161 archived files retained 118 publications, excluded 40 files and identified three duplicate versions. A supplementary bibliographic check added S126 outside the archive.

The initial and update archive groups contain 60 and 58 retained publications. By bibliographic year, 62 publications date from 2020–2024 and 57 from 2025. Archive groups and publication years are distinct. The historical selection flow is described in the manuscript. The 13 reports not retrieved cannot be matched individually to the available records.

The 40 archive exclusions carry 41 criterion assignments. Historical title/abstract screening codes are reported separately in the manuscript. The current E3 decision for historical reference [101] (X005) is recorded in the crosswalk.

## Files

| File | Contents |
|---|---|
| data/corpus.csv | 119 publication-level records, codes, documentary appraisal and rationale |
| data/corpus.json | The same records and metrics in structured form |
| data/decisiones.csv | Final decisions for 161 archived files |
| data/decisiones.json | Structured version of the decision ledger |
| data/metricas.json | Counts, appraisal summaries and cross-tabulations |
| data/enlaces.csv | DOI or source links for retained publications |
| data/cruce_bibliografico.csv | Crosswalk for historical references [95]–[123] |
| data/verificacion_huellas_archivo.csv | Recorded and recalculated archive checksums from the documentary audit |
| data/nota_cotejo_documental.md | Scope and limits of the identity checks |
| data/ratificacion_autores.json | Recorded confirmations of specific decisions, without individual score vectors |
| data/alcance_evaluacion_conjunta.md | Scope of the reported joint review and limits of the consolidated appraisal |

Codes may overlap. Q3 marked NA is inapplicable and is not a zero. The 107 complete appraisals comprise 100 High and seven Moderate; 12 records are unclassified. These categories describe documentary reporting and do not establish risk of bias or independent inter-rater agreement. The documentary assessment was AI-assisted. The authors report reviewing selection and coding decisions and discussing discrepancies as a team. The ledger contains consolidated judgments, not three independent Q1–Q5 score vectors. Complete individual pre-discussion scores and item-level disagreement histories are unavailable, so no inter-rater coefficient is reported. S126 has no archived-file checksum. See [the joint-review scope note](data/alcance_evaluacion_conjunta.md).

The source PDFs are not redistributed. Checksums identify the assessed archive copies, which may differ from versions reached through publisher links. Study identifiers are stable and gaps are intentional.

## Historical files

The directories data/2020-2024/ and data/2025/ retain historical working files. They are not the final analytical corpus. Use the files directly under data/ for the current analysis.

## RQ2 and RQ4 evidence mapping

The supplementary mapping uses the recorded rationales for all 119 publications and targeted full-text extraction for S028, S037, S090, S092 and S100. Five further records received limited abstract or published-passage checks. The remaining 109 rely on recorded rationales. Four of the five full-text copies match the archive hashes; S092 matches by title and DOI but has a different hash. Counts describe explicit evidence in the records checked.

| File | Contents |
|---|---|
| data/registro_revision_RQ2_RQ4.csv | 952 indicator decisions with evidence scope, basis and source links |
| data/matriz_RQ2_RQ4.csv | Publication-level practice and outcome indicators, scope and existing validation codes |
| data/evidencia_RQ2_RQ4.csv | Evidence basis and source link for each positive indicator |
| data/metricas_RQ2_RQ4.json | Counts, study IDs and sensitivity results excluding S037 |
| data/generar_matriz_RQ2_RQ4.py | Reproduces the mapping outputs from corpus.csv and the recorded assignments |
| data/README_RQ2_RQ4.md | Indicator definitions, provenance and limitations |

A zero indicates no explicit support in the evidence checked, not absence in the publication. S037 shares two authors with this review. Its exclusion from the sensitivity check leaves 118 records without a documented modular-architecture example in this mapping. The original eligible corpus remains 119.

The documentary reassessment used AI assistance. The decision register records the evidence supporting each assignment. Independent human ratings for this reassessment are not available. Previous confirmations in ratificacion_autores.json do not cover these new assignments. P1 includes 15 records, P2 one, P3 three and P4 two. O1 includes one record and O2 two. O3 and O4 are illustrative checks.

## Search strategies and manual update

The initial search targeted 2020–2024. The authors confirm April 2026 as the consultation month and full-year coverage for the manual 2025 update. The manuscript reports database-specific forms confirmed by the authors as strategies used in the review. The earlier manuscript presented one general expression.

| File | Contents |
|---|---|
| data/busquedas_estrategias_reportadas.json | Transcription of the reported forms and their provenance and limits |
| data/inventario_hojas_2025.csv | Five workbooks and eight sheets, decisions, blank rows, hashes and stored file properties |
| data/verificar_inventario.py | Checks row reconciliation and optionally compares the inventory with local XLSX files |
| data/README_busquedas.md | Scope of the search documentation and manual update |

The inventory is published as a derived CSV. Four sheets in All Articles.xlsx overlap the database-labelled workbooks. Blank rows are not exclusions. The raw workbooks are not distributed. See [search documentation](data/README_busquedas.md) for counting rules and verification instructions.

The Scopus form includes 2025 in its year limits. The other forms do not show year filters. Original exports and complete execution logs by database are unavailable. The workbooks do not establish that each form was rerun unchanged in the manual update. The aggregate workbook overlaps the database-labelled workbooks. Workbook rows are not query hit counts, and file properties do not establish execution dates. The historical PRISMA counts and the 119-publication corpus are unchanged.

## Eligibility of secondary syntheses and denominators

Secondary syntheses and taxonomies are eligible when they explicitly cover AI-assisted video-game development methods or workflows and relevant applications. Their summaries of prior experiments do not count as original validation. The current assessment applies the scope and content criteria to all publication types. Individual historical screening decisions by type are unavailable.

The full descriptive corpus has 119 publications. It comprises 105 primary or conceptual contributions, 11 pure secondary syntheses, two mixed contributions and one contextual agenda. Excluding only the 11 pure syntheses gives 108. C4 occurs in 13 publications, including the two mixed contributions. V1–V4 counts remain 41, 74, 11 and 45 in both denominators. Q3 and total-score categories use 107 applicable records, with 12 Q3 values marked NA.

| File | Contents |
|---|---|
| data/resumen_denominadores.csv | Type-specific counts, validation codes and Q3 applicability |
| data/verificar_denominadores.py | Reproduces the denominator summary from corpus.csv |
| data/README_denominadores.md | Eligibility rationale, scope and limitations |

The underlying studies cited in reviews were not deduplicated or pooled. Archive groups, publication-year groups and conditional cross-tabulations retain their own denominators.

## Scope of engineering and industrial evidence

The five-dimensional map describes reported approaches, evaluation and contributions. It does not estimate proximity to production readiness, scalability, maintainability or industry-wide adoption. The practice indicators are based on recorded rationales, five targeted full-text cases and five additional limited source checks. The other 109 records rely on recorded rationales alone. See [the evidence scope note](data/alcance_madurez_industrial.md) for counts, sensitivity and limitations.
