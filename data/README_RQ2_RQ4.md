# RQ2 and RQ4 documentary reassessment

The mapping covers the recorded rationales for all 119 publications. Five cases (S028, S037, S090, S092, S100) received targeted full-text checks. Four copies match the archive hashes. S092 matches by title and DOI but the available copy has a different hash. Five further records received limited checks. S042 uses the authors’ abstract in the university record, S065 the author's related thesis abstract and the recorded conference rationale, and S052, S096 and S102 selected published passages. The remaining 109 records use recorded rationales alone. No new full-text extraction was performed for these 114 records.

## Decision register

registro_revision_RQ2_RQ4.csv contains 952 documentary decisions, eight indicators for each of 119 publications. A 1 means explicit support under the rule. A 0 means the checked evidence did not establish the indicator. It does not establish absence in the publication. Join study_id to corpus.csv for the original recorded rationale. Supplementary URLs identify the additional sources where used.

The reassessment added S042 and S065 to P1. S042 was removed from O2 because the recorded project execution times do not establish the computation time of the tool or algorithm. The related source abstract does not resolve that distinction. The sensitivity analysis excludes S037 from the denominator and indicators.

## Rules

- P1 requires an explicit implementation or integration of the AI-assisted tool in a game engine. A platform name alone is insufficient.
- P2 requires an explicit modular software architecture. Specialized submodules alone are insufficient.
- P3 requires automated test generation or agent playtesting as a tool contribution. Testing the research prototype itself does not qualify.
- P4 requires industry or domain-expert input to development or analysis. Participation only in usability evaluation does not qualify.
- O1 records reported human task time. O2 records tool or algorithm computation time or processor load. O3 and O4 describe perceived or proposed savings in the five targeted cases. These two indicators are illustrative, not exhaustive.

## Files

- matriz_RQ2_RQ4.csv contains the publication-level indicators and evidence scope.
- evidencia_RQ2_RQ4.csv lists the basis for positive indicators.
- metricas_RQ2_RQ4.json reports counts and the S037 sensitivity check.
- generar_matriz_RQ2_RQ4.py rebuilds the outputs from the decision register and corpus.csv.

The reassessment used AI assistance. It does not establish independent human agreement or a full-text review of the entire corpus. S037 was coauthored by two authors of this review, which may affect the purposive selection of cases.
