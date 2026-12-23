> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/illustration-workflow.md

# Visual Intelligence & Illustration Master — 2.10.0-rc.1 / HOLD

Candidate only; not a replacement for the V2.9 production workflow. No publication or automatic deployment. No external generation request is executed. Existing rendering paths remain untouched.

## Tested paths
- `illustration_master.py PLAN OUTPUT`: extract explicit reviewed PDF image crops, validate exact hashes, compose picture/caption panels, and enrich the VSH 1080x1920 fixed-timeline source. Requires PyMuPDF, Pillow, FFmpeg. Audio is stream-copied. Header and footer remain in place; central data region is uniformly scaled to 75% in this profile. Inputs are limited to this validated geometry and explicit scene bounds. Crop coordinates refer to the largest embedded image on each PDF page, not page coordinates. Reject missing/out-of-range crops, duplicate assets, missing provenance, or noncontiguous shots. `office_extract` extracts embedded PNG/JPEG/WebP from PPTX/DOCX; it does not yet resolve per-slide/page relationships. Report illustrations are not authenticated photos and commercial rights are unverified.
- `illustration_planner.py`: 20 sector topic profiles, local source priority, exact topic matching, basic shot planning from declared scene bounds/topics, geometry, fail-closed gate. Host must inspect reports and supply factual topic annotations; no automatic speech-to-image model, web crawling or paid image generator.
- `illustration_audit.py UAT_DIRECTORY`: independent decode comparison at 10 fps, dimensions/frame count/duration, exact AAC packets, panel-template coverage, header/footer/data reflow pixel proxies, black frames, near-static transitions. Requires OpenCV/NumPy. Not OCR, acoustic alignment or independent financial validation.
- `test_illustration.py UAT_DIRECTORY`: actual VSH artifacts and negative cases. Needs external UAT bundle/source PDFs/MP4. These private assets are intentionally not bundled with plugin code.

## Workflow
1. Inspect actual research report and source rights; use report assets first. Keep source report, page, embedded image xref, crop coordinates, topic, hash and rights status.
2. Identify scene bounds from native storyboard/token timing when available. For existing MP4 only, review visual boundaries and source timing; do not claim word-level semantic timing.
3. Host supplies reviewed relevant topic and crop per scene; local planner can rank exact matching assets. Unknown or mismatched sources hold.
4. Use safe geometry. Never cover numbers/subtitle/source. For VSH the source central content is scaled, not reconstructed; verify readability and content manually.
5. Render only a candidate, with audio copied. Compare decoded output; inspect full resolution frames for every asset. If poor, replace asset/geometry and rerun.
6. Existing native renderer, editorial and financial gates remain required for release. Rights, semantic/broadcast QA, multiple layout/aspect profiles, another full video and full regressions must be closed. Do not deploy this candidate without actual release authorization and evidence. No automatic publication.

## Current limitations
16 manually reviewed report crops in VSH; 2 FPT report crops and 10s hook overlay, 18 unique embedded HPG images. No guarantee of asset authenticity or commercial rights. Only one VSH fixed-region reflow and one manual FPT safe overlay tested, no full 12-layout renderer, no animated B-roll beyond image changes, no AI-generated images. No source project/timing ledger for VSH, no independent OCR/acoustic QA. The 16 images include small crops; no claim of full-HD source photo quality. Candidate media is a derivative of supplied video and not a re-render of its original storyboard.
