> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/semantic-workflow.md

# V1.7 – Semantic Motion Synchronization Master

## Runtime / mode
ChatGPT creates a verified claim ledger and structured story; deterministic code compiles timing. `semantic_mode` is `off` (default, legacy), `observe` (V1.6 schedule, evidence collection), or `align` (opt-in retiming). Use `voice_mode: native_karaoke` or provided audio with alignment rows validated by audio_engine. No provider call is performed; use existing approvals and rights checks for external voice, music, footage. Never pass a reference-only asset. No gateway. Full HD 1080x1920, 30 fps supported; preview 540/720.

## 9 modules implemented in semantic.py
1. Semantic Script Parser: exact NFC/whitespace token spans, digits and unit, signed `âm` or explicit sign. Financial Entity Recognition: exact matches in 55-entry dictionary and declared labels (not a trained NER; arbitrary tickers not inferred).
2. Claim-to-Visual Mapping: numeric claim must match the value, explicit unit, and nearest preceding declared label within 8 tokens and same sentence. Ambiguous signed “giảm 5%” is not converted into a negative value; write an unambiguous signed claim. Numbers formatted with 3 decimal digits following separators are refused due to grouping ambiguity. No inferred written-out Vietnamese numbers. For text items, optional anchors map a zero-based string index to a unique literal phrase in narration AND displayed item.
3. Word-to-Motion: target frame = ceil(start_sample*30/48000). Native boundaries are from synthesized PCM chunks; provider timestamps or external alignment are only as verified as supplied. No linear time estimates.
4. Number Reveal: retime the existing layer, no numeric interpolation or changed values. 10 quantitative templates supported by exact topology. Compound threshold/line/donut/before_after layers await latest associated input; labels/axes may appear earlier and derived values are not independently spoken. Text titles/items containing unaligned digits flagged P1. All 20 template source unchanged.
5. Dynamic Animation Timeline: delay=(target frame-0.5)/30. Original fade/reveal duration 0.32s preserved; earliest active opacity rather than full legibility is measured. Recalculate scene duration floor, never cut audio or stretch speech. Reordering is by delay, existing paint order stays intact.
6. Semantic B-roll: optional `semantic_broll_anchor` and approved composition asset; only use procedural original background until matching frame, then cut to cleared asset; pan starts from zero at trigger. No semantic claim about actual footage; inherited transition replaced by cut and reported. Primary asset effective frame counts separately reported; V1.6 scene-level B-roll ratio is planned, not actual visible area.
7. Auto Repair: only scheduling changes; original per-layer SHA-256 checked. No change to narration, values, units, evidence, assets or text. If mapping fails, block numeric alignment, not auto-rewrite story or invent timings.
8. A/V Semantic Audit: compositor activation measured inside actual frame loop, per-event signed error (ms), early/fail counts, mapped claim count and issues; decode real MP4 event frames and preceding frame, measure local ROI difference and export JPEGs. Decoded evidence is a proxy, not OCR; no guarantee all glyphs visible at first fade frame. Acoustic review unverified.
9. Quality Gate: existing rights/audio/Broadcast P0 remain; all mapped events in align must activate at target or +1 frame and never early. Missing numeric anchors fail closed. Unmapped numeric text or absent timing can require review. No semantic certification based on technical PASS; Fidelity is separate descriptive score and may decline when timeline changes.

## Example and commands
`semantic.example.json` is a short illustrative signed-bar + conclusion fixture without assets. Copy to project root, then optionally add approved registered asset and explicit B-roll anchor. Generate original 8-group library with `python visual_assets.py PROJECT_ROOT` and insert assets from `assets.json` in the project, assign composition `asset_id` e.g. `market`. Do not copy source video.

```
python render.py PROJECT_ROOT/project.json NEW_OUTPUT_DIR
python test_semantic.py
```
For A/B set `semantic_mode: observe` then `align`; render to different empty directories. Use identical project except mode. Compare actual MP4, `semantic_qa.json`, `broadcast_qa.json`, `fidelity_qa.json` (if reference_style true), SHA-256 of SRT/audio and event JPEGs. Short samples are not representative of all content. Full HD prior V1.6 grade can be expensive; never claim render succeeded unless file exists and decode passed.

## Scope
This is a skill-based pipeline, not an MCP server, native GUI, trained multimodal semantic model or independent forced aligner. Content verification, real B-roll/voice licensing, perceptual quality and commercial release require human review. Premium services retain existing approval gate. If no token timing or runtime, provide honest blocked status or unaligned draft with explicit opt-in. Never label a planned schedule as actual measured output.
