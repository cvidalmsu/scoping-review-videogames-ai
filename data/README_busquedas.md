# Search strategy and 2025 update

The manuscript reports the database-specific strategies confirmed by the authors. The JSON transcribes the forms shown in the manuscript. It is not an original query export or execution log. The earlier manuscript showed a single general expression.

The initial search targeted 2020–2024. The authors confirm April 2026 as the consultation month and full-calendar-year coverage for the manual 2025 update. Exact dates by database, original exports and a complete execution log are unavailable. The Scopus form displays a 2020–2025 year filter. The other forms do not display a year filter. The available documents do not establish that every form was rerun unchanged for the update.

[inventario_hojas_2025.csv](inventario_hojas_2025.csv) inventories five available workbooks and eight sheets. Four sheets belong to All Articles.xlsx and overlap the database-labelled workbooks. The inventory includes rows including the header, recorded decisions, blank rows after the header, nonblank rows without a decision, SHA-256 file hashes and stored creation and modification properties.

For each sheet, the header plus the decision counts, blank rows and nonblank rows without a decision equals the reported row count. Blank rows are not exclusions. The aggregate and database-labelled sheets must not be summed as independent search results. File properties are stored workbook metadata and do not establish search execution dates.

Run `python3 verificar_inventario.py` to check the published counts. With the original local XLSX files and openpyxl installed, run `python3 verificar_inventario.py --workbooks /path/to/workbooks` to compare the inventory with the files. The raw workbooks are not distributed here.

The historical combined PRISMA flow and the retrospective archive audit remain as reported in the manuscript. No new search or new screening was conducted for this documentation update.
