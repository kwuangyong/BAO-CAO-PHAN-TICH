> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/multichannel-workflow.md

# V2.8 Multi-Channel Content Factory

Use only a V2.7 recovered fixed-timeline draft with its independently retained `reference_lock_final.json`, `editorial_qa.json`, `project.json`, `claims.json`, `master.srt`, `word_timing.json`, and `master.mp4`. Do not generate a new lock from a candidate being tested. This adapter currently supports the institutional observed-multiple ledger (close, P/E and P/B latest/median/min/max) with ALGO/Pilot source, dates and evidence hashes. Other topics require an explicit verified adapter; don't invent a mapping. The prior publication and premium blocks carry forward.

Run in local Python/FFmpeg environment with Pillow, NumPy, Noto Sans fonts and libass:

```
python multichannel.py /path/repaired_final /path/reference_lock_final.json /path/new_products --short-scenes 3
python multichannel.py /path/repaired_final /path/reference_lock_final.json /path/new_products --verify
python test_multichannel.py /path/repaired_final /path/new_products
```

The output folder must be new. Preserve the source files. Vertical is an exact copy of the recovered master. Landscape 1920x1080 and square 1080x1080 are no-crop reframes with the complete portrait at 576x1024, a separate editorial side panel and large synchronized subtitles. They are not fresh native landscape/square storyboard renders; resized original captions/chart text may be smaller than native broadcast typography. Full-duration audio is stream copied. The short is a whole-scene prefix ending with a closing caveat (15–60s), video packets preserved, audio trimmed/re-encoded; do not claim omitted statistics. Use native V1.9 longform renderer for new validated long-form projects; V2.8 distributes existing complete master without padding. A 3–10 minute version requires additional approved research/storyboard and fresh editorial/broadcast validation; not demonstrated here.

Produce source/date/unit-linked VIP advisory, Facebook, Zalo, TikTok, YouTube text, 1080x1350 infographic, and 1280x720 thumbnail with draft warning and date. Deterministic generator only; no social posting, no external API, no added spend. Texts are factual drafts, not recommendations. The gate checks locks, packet identity, exact expected text, regenerated artwork/ASS, stream lengths, decode, loudness, sampled comparison of reframed portrait to source, and short prefix audio correlation. These are technical derivative checks, not OCR or fresh Broadcast/Fidelity/Semantic measurements in alternative aspect ratios. Preserve V2.7 original gate and review each derivative manually; distribution remains BLOCKED pending human/compliance/rights review. Never infer approval from technical success. No new voice or footage. User must explicitly approve any external service use or distribution.
