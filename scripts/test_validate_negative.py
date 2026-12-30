import json, shutil, subprocess, sys
from pathlib import Path
base=Path('commerce-video-skill/runs/olay')
root=Path('commerce-video-skill/runs/_negative_tests')
if root.exists(): shutil.rmtree(root)
root.mkdir(parents=True)
results=[]
def mutate_json(path, fn):
 x=json.loads(path.read_text(encoding='utf-8-sig')); fn(x); path.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def run_case(name, mutate):
 d=root/name; shutil.copytree(base,d); mutate(d)
 p=subprocess.run([sys.executable,'commerce-video-skill/scripts/validate_run.py',str(d)],capture_output=True,text=True)
 report=json.loads((d/'validation_report.json').read_text(encoding='utf-8'))
 results.append({'case':name,'exit':p.returncode,'passed':report['passed'],'errors':report['errors']})
run_case('unknown_claim_used',lambda d: mutate_json(d/'product_ledger.json',lambda x: x['claims'][0].update({'status':'unknown','used_in_script':True})))
run_case('cover_mismatch',lambda d: mutate_json(d/'publish_pack.json',lambda x: x.update({'cover_text':'wrong'})))
run_case('no_bgm_license',lambda d: mutate_json(d/'audio_manifest.json',lambda x: x['bgm'].pop('license',None)))
run_case('late_hook',lambda d: mutate_json(d/'storyboard.json',lambda x: x['scenes'][0].update({'end':4})))
print(json.dumps(results,ensure_ascii=False,indent=2))
