> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/fullscreen-workflow.md

# Cinematic Full-Screen & Smart Annotation RC2 — HOLD

1. Inventory report-native image bytes with `report_inventory`. Select a subject manually and verify original dimensions, identity and rights. `pixels` and `smart_crop` reject enlargement or crop that removes the declared subject. An eligible image is not proof of sharpness, accurate identity, or rights.
2. Author explicit shots with exact frame ranges, topic, asset digest, focus, 2–6 word annotation, and a separate checked claim list. The current router uses exact topic matching, not autonomous search or acoustic alignment. The illustration generator in `fullscreen_art.py` draws native 1620×2880 diagrams, not photographs. No provider calls.
3. Run `python fullscreen.py highlight_timeline.json asset_ledger.json OUTPUT`. Source audio is copied; every video frame is newly rendered. No subtitle or note text is inherited. Only concise annotations, important KPI, necessary source and disclosure remain. Center crop and restrained zoom are implemented; the user/host must review the focus and output.
4. Run `python fullscreen.py highlight_timeline.json asset_ledger.json OUTPUT --audit-only`. QA compares decoded shot midpoint samples and actual frame/packet metrics. Planned image coverage is not independent full-frame pixel classification. Confirm visual readability, semantic match and content in a human review. Never infer commercial license from a report.
5. Targeted repair is operator-directed, not automated error discovery. Do not reuse a chunk after a source, shot, asset, claim or renderer change unless the exact inputs were recorded and verified; otherwise fully rebuild. Existing RC2 demonstration shows 3 shots rebuilt with 15 unchanged hashes, not a general repair certification.
6. The release candidate is not published: old V2.9.0 remains active. Four legacy test suites lack historical fixtures; verified real VSH photos of sufficient native resolution and independent semantic/audio/rights review are unavailable. No distribution.

## Limitations
No photographic super-resolution, no neural image generation, no internet retrieval in this code, no independent acoustic timing or OCR, no autonomous subject segmentation. Native vertical rendering exercised on VSH (90s) and HPG (6s); landscape and square geometry unit tests only. No paid services. No external uploads or publication. Do not claim twelve modules are fully implemented or certified.
