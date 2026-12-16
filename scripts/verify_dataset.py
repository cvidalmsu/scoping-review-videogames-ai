#!/usr/bin/env python3
from pathlib import Path
import csv, json, collections
root=Path(__file__).resolve().parents[1]
D=root/'Supplementary_Data'
ledger=json.loads((D/'registro_fuentes.json').read_text(encoding='utf-8'))
corpus=json.loads((D/'corpus_reconciliado.json').read_text(encoding='utf-8'))['records']
with (D/'corpus_y_appraisal_documental.csv').open(encoding='utf-8-sig',newline='') as f:
    matrix=list(csv.DictReader(f))
counts=collections.Counter(r['status'] for r in ledger)
assert counts=={'INCLUDED':125,'EXCLUDED':33,'DUPLICATE':3},counts
assert len(corpus)==len(matrix)==125
assert [r['study_id'] for r in corpus]==[f'S{i:03d}' for i in range(1,126)]
for a,b in zip(corpus,matrix):
    assert a['study_id']==b['study_id'] and a['sha256']==b['sha256']
    assert all(b[f'Q{i}']==('NA' if a['Q'][f'Q{i}'] is None else str(a['Q'][f'Q{i}'])) for i in range(1,6))
    for dim in ('TA','MD','AD','VA','RC'):
        assert b[dim]==','.join(a[dim])
assert sum(r['phase']==1 for r in corpus)==64
assert sum(r['phase']==2 for r in corpus)==61
print(json.dumps({'status':'PASS','included':125,'phase_1':64,'phase_2':61,'full_text_excluded':33,'full_text_duplicates':3,'assessed_files':161},indent=2))
