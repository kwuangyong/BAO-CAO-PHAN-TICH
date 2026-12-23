> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/storytelling-workflow.md

# V2.6 — Visual Storytelling & Motion Design Master

## Scope and constraints
Native opt-in, no network or provider call. Requires a completed V2.5 technical
draft with `premium_qa.json`, `project.json`, `word_timing.json`, MP4, and all
QA files. Original project must use `longform: true`, `cinematic_mode:
adaptive`, `semantic_mode: align`, full composition with native illustrative
still assets. No automatic edit of existing custom shot plans, provided voice,
licensed recordings or semantic B-roll anchors; use existing V2.5 flow instead.
Do not claim real footage, neural voice, forced alignment, or perceptual quality.
Financial cards, source/date, numeric values, claims, script, timeline and
assets must stay unchanged. No edits to the locked research bundle.

## Execution
Work in the directory with the exact original `visual_library` and original
asset registry. Use the verified V2.5 baseline output folder. Prepare a distinct
project:
```
python story_optimizer.py prepare BASELINE WORK_DIR
python render.py WORK_DIR/story_v260.json WORK_DIR/render_v260
python story_optimizer.py compare BASELINE BASELINE_PREMIUM_QA WORK_DIR WORK_DIR/story_qa.json WORK_DIR/render_v260
```
`prepare` uses exact original token timings and refuses any plan overwriting an
existing project. It preserves the entire original asset registry and checks
paths/hashes/illustration labels. Recheck all preflight rules before encoding.
Resume using the original `render.py --resume` contract, no changed source or
input across checkpoints. Do not infer cross-chat persistence.

## Design
Narrative arc is deterministic classification from existing template type, not
a new narrative or reordering. The director alternates four bounded camera
styles; an optional second shot starts at an unambiguous sentence-onset phrase
near the middle of the existing narration. The first layer alone may use fade
instead of slide; it keeps its exact raster/delay/position. Financial layers
retain all V2.5 semantic reveal schedules. Non-data roles can add an original
non-numeric schematic (lens, flow, document, uncertainty, check) on the backdrop
BEFORE financial overlays. These shapes are conceptual illustrations, not
measurements. Grade the static backdrop once per shot; render each frame at
30 FPS using bounded focal crop. Camera is linear, not AI subject tracking.
Reference profile uses the bundled 4fps sampled fingerprint and heuristic
candidate cuts, not real footage or human shot labels.

## Gate
Use `story_optimizer.py compare` with actual decoded baseline and candidate
MP4s. Compare exact project content modulo authorized `storytelling_mode`,
`cinematic_shots`, `story_motion`. Recompute project from baseline and timings.
Verify hashes, format, duration, actual decode, V2.5 QA, longform/continuity,
source registry, audio and SRT/word timing identity, all semantic events,
audio levels, zero provider calls. Require Broadcast nonregression, strict
Fidelity increase, holdout nonregression, lower decoded near-static transition
share, non-increasing longest near-static run, higher median frame delta.
Near-static uses Broadcast's 10fps 135x240 grayscale and 0.20 threshold;
this is not audience attention. KEEP_BASELINE if a candidate misses ANY
selection condition. Report actual failures; no forced PASS.
No commerce approval: human financial, visual, acoustic, rights and compliance
review still required. Native fallback is not premium mode.

## Test
`python test_story_motion.py BASELINE WORK_DIR` runs locked-project and synthetic
negative assertions. Test fixtures are not market facts. Full-length UAT
requires actual encoded output and side-by-side review.
