# Professional Infographic Toolkit — External GitHub Catalog

> For Muse / Claude Code / report agents. Use with `skills/equity-research-infographic/SKILL.md`. This catalog **does not vendor external repositories** and does not change existing Python templates, assets, dependencies, or report pipelines. It provides vetted upstream references and a selection policy for institutional equity research infographics. Last reviewed: 2026-12-23.

## Source repositories and intended roles

| Upstream GitHub repository | Best research use | Suggested integration | Caution |
|---|---|---|---|
| [apache/echarts](https://github.com/apache/echarts) | Financial time series, stacked/mixed charts, waterfalls implemented with series, heatmaps, treemaps, Sankey | Use JS/HTML renderer for interactive drafts; export vector or high-res image, then embed | Do not use browser screenshots as authoritative numbers; manually QA ticks and labels |
| [d3/d3](https://github.com/d3/d3) | Bespoke SOTP bridges, allocation flow, ownership trees, annotated small multiples | Custom SVG generation, precise geometry and typographic hierarchy | More engineering effort; avoid gratuitous animation |
| [plotly/plotly.py](https://github.com/plotly/plotly.py) | Financial scenario surfaces, heatmaps, multi-factor sensitivity, data exploration | Python generation; export via compatible image engine | Verify export dependencies and font embedding |
| [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | Reproducible static charts, EPS bridges, trading comps, PDF-ready vector output | Primary safe Python backend; SVG/PDF/PNG export | Set Vietnamese-capable font explicitly and inspect minus signs |
| [vega/altair](https://github.com/vega/altair) | Declarative quantitative research charts, transparent mapping from tabular data to marks | Generate spec from verified model tables; SVG/PNG export with supported runtime | Check renderer compatibility and exact output |
| [antvis/G2](https://github.com/antvis/G2) | Dense statistical and financial charts, sophisticated declarative visualizations | JS-based experimental rendering | Pilot separately before production use |
| [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) | Organization charts, value chains, process diagrams, timeline drafts | Diagram-as-code; SVG with CLI or controlled renderer | Prefer manual SVG polish for final institutional typography |
| [mermaid-js/mermaid-cli](https://github.com/mermaid-js/mermaid-cli) | Converting Mermaid syntax to SVG/PNG | Optional render-stage CLI in a separate environment | Browser/Chromium dependencies; not auto-installed |
| [mingrammer/diagrams](https://github.com/mingrammer/diagrams) | Workflow architecture and research-factory process documentation | Python/Graphviz-backed architecture diagrams | Icons are IT-oriented; not a good default for financial figures |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | Storyboarding and collaborative conceptual sketches | Reference / hand-drawn draft only | Hand-drawn look may conflict with institutional final design |
| [python-visualization/folium](https://github.com/python-visualization/folium) | Prototyping geospatial asset location maps | HTML maps for exploration; export approved visuals separately | Map tile licensing and attribution, geocoding validation, not an offline PDF renderer |

All listed repository paths were checked as existing public GitHub repositories; **license and version compatibility must be verified on the specific version before copying, vendoring, distributing, or installing**. Linking to a public repo is not a license grant for its assets. This catalog intentionally copies no third-party code, sample charts, images, fonts, or icons.

## Choice by the question the page answers

| Question to answer | Visual form | Preferred tool |
|---|---|---|
| Why did EBIT / LNST change? | Numerically reconciled waterfall / earnings bridge | Matplotlib or D3 |
| Where does enterprise value come from? | SOTP or RNAV bridge | D3 or Matplotlib |
| How sensitive is target price to assumptions? | 2D heatmap with labeled center cell | Matplotlib / Plotly |
| What drives a facility or project? | Value-chain process with real asset anchor imagery | Mermaid draft then SVG polish |
| Who owns which subsidiaries? | Ownership tree, stake percentage, consolidation grouping | Mermaid/D3 |
| How do JV profits convert to cash? | Profit bridge alongside distributions / CFO | Matplotlib |
| How much land is monetizable? | Verified geospatial asset map + commercial status | Folium exploratory map, authored SVG report map |
| How does valuation compare across peers? | Football field, P/B scatter, aligned multiples | Matplotlib |
| What changed across time? | Line, indexed trend, small multiples | Altair / Matplotlib / ECharts |
| What are the true catalyst gates? | Timeline with verified evidence and conditional milestones | Mermaid draft / SVG final |

## Muse production protocol

1. **Read existing SKILL.md first** and build Sector Profile, Slide Plan and Visual Design Plan.
2. **Search Kho-01 first** for existing industrial assets and SVG icons. Never replace factual project photographs with invented AI scenery.
3. **Read the source table**. Each chart must have dataset / reporting period / units / scope / forecast-vs-actual tag / citation. Do not guess missing numbers.
4. **Choose the chart by semantic relationship**, not visual novelty. No chart selected purely because a repo has an attractive demo.
5. **Prefer the current Python report pipeline** (`templates/report_common.py`, `templates/editorial.py`) for published slide/PDF generation. External libraries are OPTIONAL engines, not a migration request.
6. **Render at final scale**: white body pages, restrained industry palette, effective typography and numeric labels meeting `references/format-chung-linh-hoat.md`.
7. **Export deterministic assets** to SVG or 3840×2160 PNG (or PDF where supported), keeping a corresponding editable source and input data where possible.
8. **QA both data and design**: reconciliation, source, actual-vs-forecast encoding, non-zero baselines where required, overlap, overflow, Vietnamese accents, and readability at 1920 and 1280.
9. **Do not copy third-party example images or logos by default.** Resolve attribution, third-party licenses and dependencies before production.
10. **Do not modify main, CI, AI integration permissions, existing model assumptions, or assets** just to try a visualization library. Work on a feature branch and review diffs.

## Adoption plan

**Phase 0 — reference only (safe, this PR):** this catalog and selection rules. No dependencies or runtime changes.

**Phase 1 — design spike:** select a known, sourced example from BCM, DHC, or BSR. Implement three benchmark charts from internal verified tables: earnings waterfall, RNAV bridge, valuation sensitivity. Produce editable source plus static SVG/PNG. Compare against existing template at 1280 and 1920.

**Phase 2 — optional adapters:** introduce a thin chart renderer API (input: vetted tabular data + chart semantic + sector theme; output: vector / high-res image + metadata) behind a feature flag. Document pinned versions, licenses and export tests. Keep `report_common.py` fallback.

**Phase 3 — production gate:** only adopt adapters that pass numeric, visual, reproducibility and operational regression checks. Require review before changing existing Muse/Claude Code workflow.

## Licenses and production checks

Before actually embedding third-party code/assets: review upstream LICENSE and dependency licenses, pin compatible versions, preserve required notices, scan supply-chain risk, and confirm commercial distribution rights. Map tiles and photography carry independent rights; an open-source rendering library does not grant the right to redistribute those assets.
