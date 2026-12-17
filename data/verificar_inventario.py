"""Verify the published inventory; optionally compare with local XLSX files.
Usage: python3 verificar_inventario.py [--workbooks /path/to/xlsx]
Use --write only to regenerate the CSV from the supplied workbooks.
The optional XLSX comparison requires openpyxl.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import re

BASE = Path(__file__).resolve().parent
FIELDS = [
    'workbook', 'sheet', 'rows_including_header', 'decision_incluido',
    'decision_excluido', 'decision_excluido_provisional', 'other_decisions',
    'workbook_sha256', 'file_created_property', 'file_modified_property',
    'blank_rows_after_header', 'nonblank_rows_without_decision',
]


def inventory(directory):
    import openpyxl
    result = []
    for path in sorted(Path(directory).glob('*.xlsx')):
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for sheet in book:
            rows = list(sheet.values)
            counts = dict.fromkeys(
                ['decision_incluido', 'decision_excluido',
                 'decision_excluido_provisional', 'other_decisions',
                 'blank_rows_after_header', 'nonblank_rows_without_decision'], 0)
            labels = {'INCLUIDO': 'decision_incluido',
                      'EXCLUIDO': 'decision_excluido',
                      'EXCLUIDO (PROVISIONAL)': 'decision_excluido_provisional'}
            for row in rows[1:]:
                if all(v is None or str(v).strip() == '' for v in row):
                    counts['blank_rows_after_header'] += 1
                    continue
                value = '' if len(row) < 3 or row[2] is None else str(row[2]).strip().upper()
                key = labels.get(value, 'other_decisions' if value else 'nonblank_rows_without_decision')
                counts[key] += 1
            record = dict(workbook=path.name, sheet=sheet.title,
                          rows_including_header=len(rows), workbook_sha256=sha,
                          file_created_property=book.properties.created.isoformat(sep=' ') if book.properties.created else '',
                          file_modified_property=book.properties.modified.isoformat(sep=' ') if book.properties.modified else '')
            record.update(counts)
            result.append({key: str(record[key]) for key in FIELDS})
        book.close()
    if not result:
        raise ValueError('No XLSX workbooks found')
    return result


def validate(rows):
    assert rows, 'Empty inventory'
    assert len({(r['workbook'], r['sheet']) for r in rows}) == len(rows), 'Duplicate sheet'
    book_hashes = {}
    for r in rows:
        assert re.fullmatch('[0-9a-f]{64}', r['workbook_sha256']), r['workbook']
        assert book_hashes.setdefault(r['workbook'], r['workbook_sha256']) == r['workbook_sha256']
        keys = ['decision_incluido', 'decision_excluido', 'decision_excluido_provisional',
                'other_decisions', 'blank_rows_after_header', 'nonblank_rows_without_decision']
        assert all(int(r[k]) >= 0 for k in keys)
        assert sum(int(r[k]) for k in keys) + 1 == int(r['rows_including_header']), r
    return len(book_hashes)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--workbooks', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    file = BASE / 'inventario_hojas_2025.csv'
    if args.write:
        if not args.workbooks:
            parser.error('--write requires --workbooks')
        rows = inventory(args.workbooks)
        validate(rows)
        with file.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    else:
        with file.open(encoding='utf-8', newline='') as stream:
            rows = list(csv.DictReader(stream))
        validate(rows)
        if args.workbooks:
            assert rows == inventory(args.workbooks), 'Workbook comparison failed'
    print(f'PASS: {validate(rows)} workbooks, {len(rows)} sheets; row counts reconcile.')
