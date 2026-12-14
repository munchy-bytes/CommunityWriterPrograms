#!/usr/bin/env python3
"""Rebuild or validate the review-only catalog from local source records."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def safe_url(value):
    p = urlsplit(value)
    return p.scheme == "https" and bool(p.hostname) and p.username is None and p.password is None


def build():
    sources = load(ROOT / "data/sources.json")
    by_source = {}
    for s in sources:
        if set(s) != {"source_id", "provider", "source_url", "kind"}:
            raise ValueError("Invalid source fields")
        if not all(isinstance(v, str) and v.strip() for v in s.values()):
            raise ValueError("Invalid source value")
        if s["source_id"] in by_source or not safe_url(s["source_url"]):
            raise ValueError("Duplicate or unsafe source")
        by_source[s["source_id"]] = s
    lead_ids = set(by_source)
    notes = {}
    for n in load(ROOT / "data/review-notes.json"):
        if n["source_id"] not in lead_ids or n["source_id"] in notes:
            raise ValueError("Unknown or duplicate review")
        if set(n) != {"source_id","observed_on","observation","topic","summary","locator","resolved_url","review_state","permission_review"}:
            raise ValueError("Invalid review fields")
        if n["observation"] not in {"payment_mentioned","program_page","paused","redirected"} or n["review_state"] not in {"preliminary", "maintainer_verified"} or n["permission_review"] != "pending":
            raise ValueError("Preview cannot claim approval")
        from datetime import date
        date.fromisoformat(n["observed_on"])
        if not all(isinstance(n[k],str) and n[k].strip() for k in ("topic","summary","locator")):
            raise ValueError("Incomplete observation")
        if n["resolved_url"] is not None and not safe_url(n["resolved_url"]):
            raise ValueError("Unsafe redirect")
        notes[n["source_id"]] = n
    details = load(ROOT / "data/program-details.json")
    for ident, d in details.items():
        if ident not in notes or set(d) != {"payment","amount","application","eligibility","instructions","ai_policy"}:
            raise ValueError("Invalid details or unreviewed source: " + ident)
        if d["payment"] not in {"cash_mentioned","mixed","conditional","historical","unknown"} or d["application"] not in {"invited","paused","unknown"}:
            raise ValueError("Invalid payment/application classification")
        if notes[ident]["observation"] in {"paused","redirected"} and d["application"] == "invited":
            raise ValueError("Unavailable program cannot invite applications")
        if d["amount"] is not None and d["payment"] not in {"cash_mentioned","historical"}:
            raise ValueError("Unsupported amount classification")
        if any(d[k] is not None and (not isinstance(d[k],str) or not d[k].strip()) for k in ("amount","eligibility","instructions","ai_policy")):
            raise ValueError("Invalid detail text")
    entries = []
    for ident in sorted(lead_ids):
        s = by_source[ident]
        if not safe_url(s["source_url"]):
            raise ValueError("Unsafe source URL")
        entries.append(dict(source_id=ident,provider=s["provider"],
                            source_url=s["source_url"],kind=s["kind"],review=notes.get(ident),
                            publication="candidate",details=details.get(ident)))
    return dict(schema_version=1,mode="review_preview",published_count=0,entries=entries)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args = p.parse_args()
    result = build()
    target = ROOT / "docs/catalog.json"
    if args.check:
        if load(target) != result:
            raise SystemExit("Preview catalog out of date")
    else:
        target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("PASS:",len(result["entries"]),"discovery leads;",sum(e["review"] is not None for e in result["entries"]),"review notes; zero published opportunities")


if __name__ == "__main__":
    main()
