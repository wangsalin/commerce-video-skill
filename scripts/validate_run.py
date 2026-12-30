import json, re, sys
from pathlib import Path

BANNED = ['美白','抗炎','治疗','根治','第一','全网最低','永久','零风险']

def fail(msg, errors): errors.append(msg)
def main():
    if len(sys.argv) < 2: print('usage: validate_run.py RUN_DIR'); sys.exit(2)
    run = Path(sys.argv[1])
    errors=[]; warnings=[]; checks=[]
    def load(name):
        p=run/name
        if not p.exists(): fail(f'missing {name}', errors); return None
        try: return json.loads(p.read_text(encoding='utf-8-sig'))
        except Exception as e: fail(f'invalid json {name}: {e}', errors); return None
    story=load('storyboard.json'); ledger=load('product_ledger.json'); audio=load('audio_manifest.json'); publish=load('publish_pack.json')
    if story:
        scenes=story.get('scenes',[]); total=round(sum(float(s['end'])-float(s['start']) for s in scenes),3)
        checks.append({'name':'duration_sum','passed': abs(total-float(story.get('duration_s',-1)))<0.05,'detail':f'{total}s'})
        if story.get('aspect_ratio')!='9:16': fail('aspect_ratio must be 9:16',errors)
        if not 15 <= float(story.get('duration_s',0)) <= 20: fail('trial duration must be 15-20s',errors)
        if len(scenes)<5: fail('need at least 5 scene changes for a 15-20s trial',errors)
        if scenes and float(scenes[0]['end'])>3.2: fail('hook scene exceeds first 3 seconds',errors)
        if not any(float(s['start'])>=3 and float(s['start'])<=8 and s.get('product_ref') for s in scenes): fail('product not exposed in 3-8s window',errors)
        for s in scenes:
            if len(s.get('voice',''))<4: warnings.append(f"short voice line {s.get('id')}")
            if not s.get('caption'): fail(f"missing caption {s.get('id')}",errors)
    if ledger:
        for c in ledger.get('claims',[]):
            if not c.get('source'): fail(f"claim missing source: {c.get('id')}",errors)
            if c.get('status')=='unknown' and c.get('used_in_script'): fail(f"unknown claim used: {c.get('id')}",errors)
        raw=json.dumps(ledger,ensure_ascii=False)
        for word in BANNED:
            if word in raw: fail(f'banned term in ledger: {word}',errors)
    if audio:
        if not audio.get('voice',{}).get('voice_id'): fail('voice_id not locked',errors)
        if not audio.get('bgm') and audio.get('bgm',{}).get('mode')!='none': fail('missing BGM manifest',errors)
        if audio.get('bgm',{}).get('mode')!='none' and not audio.get('bgm',{}).get('license'): fail('BGM license missing',errors)
        if audio.get('mix',{}).get('target_lufs') != -14: fail('target LUFS must be -14',errors)
    if publish:
        if publish.get('cover_text') != publish.get('title'): fail('cover text must equal title',errors)
        if publish.get('ai_generated') is not True: fail('ai_generated flag required',errors)
        if publish.get('product_fact_sources') is None: fail('product_fact_sources required',errors)
    files=['final.mp4','captions.srt','cover.png']
    for f in files:
        checks.append({'name':f,'passed':(run/f).exists()})
        if not (run/f).exists(): fail(f'missing output {f}',errors)
    report={'passed':not errors,'errors':errors,'warnings':warnings,'checks':checks,'run_dir':run.as_posix()}
    (run/'validation_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
    sys.exit(0 if not errors else 1)
if __name__=='__main__': main()

