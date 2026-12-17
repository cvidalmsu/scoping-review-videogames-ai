"""Reconstruct a bounded evidence map from the recorded rationales, plus five targeted checks.
This is a documentary extraction, not a new full-text review of the entire corpus.
"""
import csv, json
from pathlib import Path
base=Path(__file__).resolve().parent
rows=list(csv.DictReader((base/'corpus.csv').open(encoding='utf-8',newline='')))
# Explicit evidence in the recorded rationales; targeted source checks supplement S037/S100.
practices={
 'P1_engine': '008 009 023 037 041 049 064 072 076 093 096 100 108',
 'P2_modular': '037',
 'P3_test_automation': '047 081 100',
 'P4_industry_input': '037 092',
}
# Explicit time/resource measurements in rationales or the targeted source check.
outcomes={
 'O1_human_task_time': '037',
 'O2_compute_time_resource': '042 090 096',
 'O3_perceived_time_saving': '037',
 'O4_proposed_scripting_saving': '100',
}
targeted={'S028','S037','S090','S092','S100'}
ids={r['study_id'] for r in rows}
codes={k:{'S'+x for x in v.split()} for k,v in (practices|outcomes).items()}
assert len(ids)==119 and all(v<=ids for v in codes.values())
fields=['study_id','title','source_url','basis_scope',*codes,'V1_user','V2_quantitative','V3_expert','V4_comparison','documentary_basis']
with (base/'matriz_RQ2_RQ4.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
 for r in rows:
  sid=r['study_id']; vs=set(r['VA'].split(','))
  item={k:r[k] for k in ['study_id','title','source_url','documentary_basis']}
  item['basis_scope']='rationale + targeted full-text check' if sid in targeted else 'recorded rationale only'
  item.update({k:int(sid in v) for k,v in codes.items()})
  item.update({name:int(v in vs) for name,v in [('V1_user','V1'),('V2_quantitative','V2'),('V3_expert','V3'),('V4_comparison','V4')]})
  w.writerow(item)
metrics={'n':len(rows),'targeted_full_text':len(targeted),'rationale_only':len(ids-targeted),
 'codes':{k:{'count':len(v),'ids':sorted(v)} for k,v in codes.items()},
 'validation':{v:sum(v in r['VA'].split(',') for r in rows) for v in ['V1','V2','V3','V4']},
 'excluding_S037':{k:len(v-{'S037'}) for k,v in codes.items()}}
(base/'metricas_RQ2_RQ4.json').write_text(json.dumps(metrics,indent=2)+'\n',encoding='utf-8')
print(json.dumps(metrics,indent=2))

# Export the evidence behind each positive assignment for inspection.
# Targeted details supplement the existing rationales where needed.
targeted_notes = {
 ('S037','P1_engine'): 'Targeted extraction, PDF pp. 2–3, 5–6: Unity package for level editing.',
 ('S037','P2_modular'): 'Targeted extraction, PDF pp. 2–3: modular architecture with level-building modules.',
 ('S037','P4_industry_input'): 'Targeted extraction, PDF pp. 2–3: tool developed with four independent studios.',
 ('S037','O1_human_task_time'): 'Targeted extraction, PDF pp. 5–6, Table 2: task completion and time for nine participants.',
 ('S037','O3_perceived_time_saving'): 'Targeted extraction, PDF pp. 5–6: participants perceived improved development efficiency; no controlled time-saving estimate.',
 ('S100','P1_engine'): 'Targeted extraction, PDF pp. 1–3: planning-based test generation integrated with Unity and Unreal.',
 ('S100','P3_test_automation'): 'Targeted extraction, PDF pp. 1–3: automated regression-test generation and demonstration.',
 ('S100','O4_proposed_scripting_saving'): 'Targeted extraction, PDF pp. 1–3: reduced scripting workload is a motivation; no timed control.',
 ('S090','O2_compute_time_resource'): 'Targeted extraction, PDF pp. 5–8: generation runtimes compared across algorithms.',
}
with (base/'evidencia_RQ2_RQ4.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['study_id','indicator','evidence_basis','source_url'])
 w.writeheader()
 for r in rows:
  for code,positive_ids in codes.items():
   if r['study_id'] in positive_ids:
    w.writerow({'study_id':r['study_id'],'indicator':code,
     'evidence_basis':targeted_notes.get((r['study_id'],code),r['documentary_basis']),
     'source_url':r['source_url']})
