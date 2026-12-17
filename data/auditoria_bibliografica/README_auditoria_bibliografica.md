# Bibliographic metadata audit

The manuscript bibliography contains 139 entries. The audit covers 133 Crossref DOI deposits, one DataCite arXiv record, three CEUR records, one ACM SIGPLAN programme entry and one OpenAI product citation. The source and field changes are recorded in auditoria_bibliografica.csv.

For 19 Crossref records, publisher citation metadata or the publisher PDF was also accessible. For the other 114, the publisher-deposited Crossref record was used. A DOI registry record is not evidence that the publisher landing page was inspected. The arXiv record is a preprint. The CEUR volume year and online publication date can differ.

Titles and ordered author names were compared with the registry records, using normalized text to flag differences. Publication dates and available container, volume, issue and locator fields were checked. Name parsing and similarity scores are aids to review and do not establish identity on their own. Missing fields were not invented. The audit retains the registered fields and actions so they can be inspected.

auditoria_cruce_29.csv covers the 29 historical references [95]–[123]. Twenty-eight have DOI records and [102] was checked against its CEUR PDF. The crosswalk does not reconstruct historical screening decisions. The existing disposition and study IDs are unchanged.

referencias_verificadas.bib is the bibliography used in the revised manuscript. Run python3 verificar_bibliografia.py from this directory to check key, DOI and historical-crosswalk consistency. This check does not rerun online metadata retrieval.
