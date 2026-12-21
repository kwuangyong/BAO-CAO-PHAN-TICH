"""Search the local Kho-01 assets by slide subject, with optional ticker preference."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def words(value):
    value = unicodedata.normalize("NFD", value.lower().replace("đ", "d"))
    return re.findall("[a-z0-9]+", "".join(c for c in value if not unicodedata.combining(c)))


def search(query, ticker="", kind="all", limit=3):
    tokens = words(query)
    phrase = " " + " ".join(tokens) + " "
    ticker = ticker.strip().upper()
    results = {}
    for group, source in (("image", "data"), ("icon", "icons")):
        if kind not in ("all", group):
            continue
        ranked = []
        for item in json.loads((ROOT / (source + ".json")).read_text(encoding="utf8")):
            match = ticker in item["codes"].split()
            terms = [item["title"]] + item["tags"].split(",")
            hits = [t.strip() for t in terms if " " + " ".join(words(t)) + " " in phrase]
            exact = query.strip().lower() == item["id"].lower()
            if tokens and not hits and not exact:
                continue
            if not tokens and not match:
                continue
            focus = max((len(words(t)) for t in hits), default=0)
            score = (exact, focus, len(set(hits)), match)
            row = {k: item[k] for k in ("id", "title", "codes", "note")}
            row.update(path="assets/Kho-01/" + item["file"], matched=hits,
                       ticker_match=match, available=(ROOT / item["file"]).is_file())
            ranked.append((score, row))
        ranked.sort(key=lambda pair: pair[0], reverse=True)
        results[group] = [row for score, row in ranked[:limit]]
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--ticker", default="")
    parser.add_argument("--kind", choices=["all", "image", "icon"], default="all")
    parser.add_argument("--limit", default=3, type=int)
    args = parser.parse_args()
    if args.limit < 1 or not (words(args.query) or args.ticker.strip()):
        parser.error("Supply a subject or ticker and a positive limit")
    print(json.dumps(search(args.query, args.ticker, args.kind, args.limit),
                     ensure_ascii=False, indent=2))

