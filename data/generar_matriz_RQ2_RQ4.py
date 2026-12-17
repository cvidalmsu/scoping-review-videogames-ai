"""Rebuild the bounded RQ2/RQ4 mapping from the documentary decision register."""
from pathlib import Path
import csv
import json
from collections import Counter

base = Path(__file__).resolve().parent

def read(name):
    with (base/name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))

corpus = read('corpus.csv')
ledger = read('registro_revision_RQ2_RQ4.csv')
codes = ['P1_engine','P2_modular','P3_test_automation','P4_industry_input',
         'O1_human_task_time','O2_compute_time_resource',
         'O3_perceived_time_saving','O4_proposed_scripting_saving']
ids = {r['study_id'] for r in corpus}
assert len(ids) == len(corpus) == 119
index = {(r['study_id'], r['indicator']): r for r in ledger}
assert len(index) == len(ledger) == len(ids)*len(codes)
assert set(index) == {(sid,c) for sid in ids for c in codes}
assert all(r['documented'] in ('0','1') and r['decision_basis'] for r in ledger)
positive = {c:{sid for sid in ids if index[sid,c]['documented']=='1'} for c in codes}
fields = ['study_id','title','source_url','basis_scope',*codes,
          'V1_user','V2_quantitative','V3_expert','V4_comparison','documentary_basis']
with (base/'matriz_RQ2_RQ4.csv').open('w',encoding='utf-8',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=fields)
    writer.writeheader()
    for r in corpus:
        sid=r['study_id']
        row={k:r[k] for k in ['study_id','title','source_url','documentary_basis']}
        row['basis_scope']=index[sid,codes[0]]['evidence_scope']
        row.update({c:int(sid in positive[c]) for c in codes})
        row.update({label:int(code in r['VA'].split(',')) for label,code in [
            ('V1_user','V1'),('V2_quantitative','V2'),('V3_expert','V3'),('V4_comparison','V4')]})
        writer.writerow(row)
with (base/'evidencia_RQ2_RQ4.csv').open('w',encoding='utf-8',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=['study_id','indicator','evidence_basis','source_url'])
    writer.writeheader()
    for r in ledger:
        if r['documented']=='1':
            writer.writerow(dict(study_id=r['study_id'],indicator=r['indicator'],
                                 evidence_basis=r['decision_basis'],source_url=r['publication_url']))
scope=Counter(index[sid,codes[0]]['evidence_scope'] for sid in ids)
metrics={'n':len(ids),'evidence_scope':dict(sorted(scope.items())),
         'codes':{c:{'count':len(positive[c]),'ids':sorted(positive[c])} for c in codes},
         'validation':{v:sum(v in r['VA'].split(',') for r in corpus) for v in ['V1','V2','V3','V4']},
         'excluding_S037':{c:len(positive[c]-{'S037'}) for c in codes}}
(base/'metricas_RQ2_RQ4.json').write_text(json.dumps(metrics,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print('PASS: 119 publications, 952 indicator decisions;',dict(scope))
