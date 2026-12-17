# RQ2 and RQ4 evidence mapping

The mapping covers the recorded documentary rationales for all 119 publications in corpus.csv. Targeted full-text extraction supplements five cases: S028, S037, S090, S092 and S100. The other 114 publications were not newly extracted in full for these indicators.

## Files

- matriz_RQ2_RQ4.csv contains one row per publication, the evidence scope, indicators, existing V1–V4 codes, source link and rationale.
- evidencia_RQ2_RQ4.csv lists the supporting rationale or targeted extraction note for each positive indicator.
- metricas_RQ2_RQ4.json contains counts, study IDs and a sensitivity check excluding S037.
- generar_matriz_RQ2_RQ4.py regenerates these files from corpus.csv and the recorded indicator assignments. It checks IDs and calculates counts; it does not independently validate interpretations.

## Rules

P1 marks explicit engine-based implementation or integration. P2 marks explicit modular software architecture. P3 marks automated test generation or playtesting. P4 marks industry or domain-expert input into development or analysis. Indicators overlap.

O1 marks reported human task time. O2 marks computational time or processor load. O3 and O4 identify perceived time savings and proposed scripting-effort savings in the targeted cases. They are illustrative, not a census of all benefits.

A zero means the evidence checked did not explicitly support the indicator under these rules. It does not demonstrate absence in the publication. V1–V4 describe evaluation types and do not by themselves establish benefits.

S037 was coauthored by Cristian Vidal-Silva and Nicolas A. Barriga, authors of this review. The purposive selection may introduce bias. The sensitivity check excludes S037 from the counts while retaining it in the eligible corpus.

The new assignments were prepared with AI assistance from recorded rationales and targeted checks. Author verification of these new assignments remains pending. Earlier author confirmations do not establish ratification of these indicators.
