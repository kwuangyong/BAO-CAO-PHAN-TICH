"""CLI: python -m scripts.build_report --bundle evidence.json --inputs company.json --out report.pdf"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from . import mcp_adapter as A
from .research import build, load_inputs
from .render_report import render


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bundle", required=True, help="saved MCP evidence bundle JSON")
    ap.add_argument("--inputs", required=True, help="company inputs/assumptions JSON")
    ap.add_argument("--out", required=True)
    ap.add_argument("--font-regular")
    ap.add_argument("--font-bold")
    ap.add_argument("--allow-synthetic", action="store_true", help="tests/demos only; labels output SYNTHETIC")
    ap.add_argument("--ledger-json", help="also write the audit ledger")
    a = ap.parse_args(argv)
    bundle = A.load_snapshot_bundle(a.bundle)
    model = build(bundle, load_inputs(a.inputs), allow_synthetic=a.allow_synthetic)
    res = render(model, a.out, a.font_regular, a.font_bold)
    if a.ledger_json:
        Path(a.ledger_json).write_text(json.dumps({k: c.to_dict() for k, c in model.ledger.claims.items()},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"pdf": res["path"], "claims": len(model.ledger.claims), "gaps": len(model.gaps),
                      "blocked": [b[0] for b in model.blocked]}, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
