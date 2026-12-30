import json, shutil, subprocess, sys, tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BASE_RUN = REPO_ROOT / 'runs' / 'olay'
VALIDATOR = REPO_ROOT / 'scripts' / 'validate_run.py'

def mutate_json(path, fn):
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    fn(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def main():
    results = []
    with tempfile.TemporaryDirectory(prefix='commerce_video_neg_') as tmpdir:
        root = Path(tmpdir)
        def run_case(name, mutate):
            case_dir = root / name
            shutil.copytree(BASE_RUN, case_dir)
            mutate(case_dir)
            proc = subprocess.run([sys.executable, str(VALIDATOR), str(case_dir)], capture_output=True, text=True)
            report = json.loads((case_dir / 'validation_report.json').read_text(encoding='utf-8'))
            results.append({'case': name, 'exit': proc.returncode, 'passed': report['passed'], 'errors': report['errors']})

        run_case('unknown_claim_used', lambda d: mutate_json(d / 'product_ledger.json', lambda x: x['claims'][0].update({'status': 'unknown', 'used_in_script': True})))
        run_case('cover_mismatch', lambda d: mutate_json(d / 'publish_pack.json', lambda x: x.update({'cover_text': 'wrong'})))
        run_case('no_bgm_license', lambda d: mutate_json(d / 'audio_manifest.json', lambda x: x['bgm'].pop('license', None)))
        run_case('late_hook', lambda d: mutate_json(d / 'storyboard.json', lambda x: x['scenes'][0].update({'end': 4})))

    print(json.dumps(results, ensure_ascii=False, indent=2))
    all_rejected = all(r['exit'] != 0 and r['passed'] is False for r in results)
    sys.exit(0 if all_rejected else 1)

if __name__ == '__main__':
    main()
