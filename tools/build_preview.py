#!/usr/bin/env python3
"""Rebuild or validate review-only catalog from pinned Opportunity Core registry."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def safe_url(value):
    p = urlsplit(value)
    return p.scheme == "https" and bool(p.hostname) and p.username is None and p.password is None


def build(core):
    pin = (ROOT / "config/core-revision.txt").read_text().strip()
    actual = subprocess.check_output(["git", "-C", str(core), "rev-parse", "HEAD"], text=True).strip()
    if actual != pin:
        raise ValueError("Core revision mismatch; review pin before updating")
    sys.path.insert(0, str(core / "tools"))
    from candidate_pipeline import writer_leads, build as core_build, validate_bundle
    from validate import dt
    sources, orgs = (load(core / "data" / (name + ".json")) for name in ("sources", "organizations"))
    by_name = {o["id"]: o["name"] for o in orgs}
    by_source = {s["id"]: s for s in sources}
    stamp = "2026-12-14T00:00:00Z"
    bundle = core_build(writer_leads(sources, orgs, stamp), sources, orgs)
    if validate_bundle(bundle, sources, orgs, dt("2026-12-14T12:00:00Z")):
        raise ValueError("Core lead validation failed")
    lead_ids = {p["external_id"] for p in bundle["programs"]}
    notes = {}
    for n in load(ROOT / "data/review-notes.json"):
        if n["source_id"] not in lead_ids or n["source_id"] in notes:
            raise ValueError("Unknown or duplicate review")
        if set(n) != {"source_id","observed_on","observation","topic","summary","locator","resolved_url","review_state","permission_review"}:
            raise ValueError("Invalid review fields")
        if n["observation"] not in {"payment_mentioned","program_page","paused","redirected"} or n["review_state"] != "preliminary" or n["permission_review"] != "pending":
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
        if not safe_url(s["url"]):
            raise ValueError("Unsafe source URL")
        entries.append(dict(source_id=ident,provider=by_name[s["organization_id"]],
                            source_url=s["url"],kind=s["kind"],review=notes.get(ident),
                            publication="candidate",details=details.get(ident)))
    return dict(schema_version=1,core_revision=pin,mode="review_preview",published_count=0,entries=entries)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--core",type=Path,required=True)
    p.add_argument("--check",action="store_true")
    args = p.parse_args()
    result = build(args.core.resolve())
    target = ROOT / "docs/catalog.json"
    if args.check:
        if load(target) != result:
            raise SystemExit("Preview catalog out of date")
    else:
        target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("PASS:",len(result["entries"]),"discovery leads;",sum(e["review"] is not None for e in result["entries"]),"preliminary notes; zero published opportunities")


if __name__ == "__main__":
    main()
