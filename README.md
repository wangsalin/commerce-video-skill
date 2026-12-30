# Commerce Video Skill

Evidence-led AI commerce short-video production for Douyin first, with TikTok Shop, WeChat Channels, and Xiaohongshu variants.

## What it does

- Builds a product fact ledger with claim-level sources
- Scores product fit across commission, demand, demoability, fidelity, evidence completeness, and risk
- Generates hooks, scripts, storyboards, locked product references, voice profiles, BGM manifests, captions, covers, and publish packs
- Renders local 9:16 drafts with fixed voice, original-synth BGM, post captions, and loudness normalization
- Validates duration, timing, source traceability, product exposure, AI disclosure, cover/title consistency, and audio requirements

## Install in Muse

See `MUSE_IMPORT.md`.

## Validate

```powershell
python scripts/validate_run.py runs/olay
python scripts/validate_run.py runs/thermo-mug
python scripts/test_validate_negative.py
```

## Scope

This repository includes local draft tooling and sample runs. Paid generation, platform publishing, and live affiliate APIs remain opt-in integrations.
