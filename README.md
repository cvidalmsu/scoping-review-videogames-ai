# Revised dataset for the IEEE Access scoping review

This folder contains the reconciled dataset for **AI-Assisted Tools in the Video Game Development Process: A Scoping Review (2020–2025)**. It replaces the earlier 135-publication version described in the repository’s previous README.

## Final corpus and flow

The revised corpus contains **125 publications**: 64 in the initial retrieval phase and 61 in the 2025 update. There were 697 identified records, 293 deduplication removals, 404 screened records, 254 historical title/abstract exclusions, and two screening-stage duplicate copies. During revision, 26 records were reopened (14 retained and 12 excluded), leaving 228 net screening exclusions and 174 reports sought. Thirteen were not retrieved; 161 full texts were assessed, with 33 exclusions and three duplicate full-text versions. The final set is 125 unique publications.

## Files

- `Supplementary_Data/corpus_y_appraisal_documental.csv`: one row per included publication, with source-linked codes, Q1–Q5 values, rationale, source URL, checksum, and assessment provenance.
- `Supplementary_Data/corpus_reconciliado.json`: structured 125-publication matrix and recalculated metrics.
- `Supplementary_Data/metricas_recalculadas.json`: marginal counts, cross-dimensional tables, and appraisal summaries.
- `Supplementary_Data/registro_fuentes.json`: source and final disposition records for all 161 full-text reports.
- `REGISTRO_DECISIONES_FINALES_161.csv`: human-readable version of the 161-file final-disposition ledger; includes coding fields for the 125 retained studies.
- `Supplementary_Data/correspondencias_historicas.csv`: links inherited labels to the actual source file where the link could be verified; old codes and ratings are not transferred.
- `Supplementary_Data/anotaciones_documentales/`: source-linked annotation records.
- `AUDITORIA_COHERENCIA.md`: arithmetic reconciliation, table checks, and limits of the decision record.

Source PDFs are not redistributed in this update folder. Source paths, URLs, page counts, and SHA-256 hashes are provided for traceability. Check publisher permissions before mirroring full-text files.

## Coding and reviewer provenance

The original title/abstract screening and first-pass coding were carried out by the three-member research team, which discussed differences. The surviving files do not preserve a complete record of independent, pre-discussion human decisions per item. The 161-file ledger records final dispositions, not independent votes. The current source-linked reconstruction and Q1–Q5 appraisal are a single AI-assisted documentary assessment set using OpenAI ChatGPT; they are not duplicate human ratings. No inter-rater coefficient is claimed. This limitation is also disclosed in the manuscript.

## Scope of interpretation

The initial database search is recorded as early March 2026 (exact day unavailable); the update is dated April 11, 2026. The phase counts describe retrieval phases and do not estimate annual publication trends. Validation codes refer to evidence reported in each source publication and do not imply a shared benchmark, a replicated result, or production readiness. Eleven pure secondary syntheses are distinguished from original studies for validation denominators and Q3 applicability.
