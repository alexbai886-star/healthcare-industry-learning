#!/usr/bin/env python3
"""Offline structural checks for learning ledgers, not factual verification."""
import argparse
import datetime as dt
import json
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

CATEGORIES = {"policy", "life_sciences", "medtech", "delivery", "capital"}
TIERS = {"verified_primary", "attributed_company", "corroborated_secondary"}
LAYERS = {f"L{i:02d}" for i in range(1, 9)}

def validate(data, allow_synthetic=False):
    errors = []
    def err(path, msg):
        errors.append(f"{path}: {msg}")
    def string(obj, key, path):
        val = obj.get(key)
        if not isinstance(val, str) or not val.strip():
            err(f"{path}.{key}", "nonempty string required")
            return ""
        return val
    def date(obj, key, path):
        val = string(obj, key, path)
        try:
            result = dt.date.fromisoformat(val)
            if result.isoformat() != val: raise ValueError
            return result
        except ValueError:
            if val: err(f"{path}.{key}", "expected YYYY-MM-DD")
            return None
    if not isinstance(data, dict):
        return ["root: expected object"]
    mode = data.get("mode")
    if mode not in ("live", "synthetic"):
        err("root.mode", "expected live or synthetic")
    if mode == "synthetic" and not allow_synthetic:
        err("root.mode", "synthetic data cannot pass as live; use --allow-synthetic for tests")
    start, end, retrieved = (date(data,k,"root") for k in ("window_start","window_end","retrieved_on"))
    if start and end and (end-start).days < 0: err("root.window_end","before start")
    if end and retrieved and end > retrieved: err("root.window_end","after retrieval")
    tz = string(data,"timezone","root")
    if tz:
        try: ZoneInfo(tz)
        except (ZoneInfoNotFoundError, ValueError):
            err("root.timezone","unknown timezone (install OS zoneinfo/tzdata if needed)")
    cov = data.get("coverage")
    if not isinstance(cov,dict):
        err("root.coverage","expected object")
    else:
        for key in sorted(CATEGORIES): string(cov,key,"root.coverage")
    for key in ("watchlist","concept_updates","trend_updates"):
        if key in data and not isinstance(data[key], list):
            err("root."+key,"expected list")
    events = data.get("events")
    if not isinstance(events,list):
        err("root.events","expected list"); return errors
    if len(events)>8: err("root.events","maximum 8 items")
    if len(events)<5: string(data,"limitations","root")
    ids=set()
    for i,e in enumerate(events):
        p=f"events[{i}]"
        if not isinstance(e,dict):
            err(p,"expected object"); continue
        for key in ("event_id","headline","region","facts","analysis","stakeholders","trend","counter_signal","concept","caveat"):
            string(e,key,p)
        event_id=e.get("event_id")
        if isinstance(event_id,str):
            if event_id in ids: err(p+".event_id","duplicate event ID")
            ids.add(event_id)
        ev=date(e,"event_date",p); pub=date(e,"publication_date",p)
        if start and end and ev and not start<=ev<=end: err(p+".event_date","outside window")
        if start and end and pub and not start<=pub<=end: err(p+".publication_date","new disclosure outside window")
        if ev and pub and ev>pub: err(p+".publication_date","before event")
        if e.get("category") not in sorted(CATEGORIES): err(p+".category","unknown category")
        if e.get("layer") not in sorted(LAYERS): err(p+".layer","unknown layer")
        status=e.get("evidence_status")
        if status not in sorted(TIERS): err(p+".evidence_status","invalid/counts watchlist as verified")
        sources=e.get("sources")
        if not isinstance(sources,list) or not sources:
            err(p+".sources","at least one source required"); continue
        classes=set(); independent=set(); secondary_urls=set(); date_match=False
        for j,s in enumerate(sources):
            sp=f"{p}.sources[{j}]"
            if not isinstance(s,dict):
                err(sp,"expected object"); continue
            for key in ("issuer","title","claim_scope","independence_group"):
                string(s,key,sp)
            url=string(s,"url",sp)
            try:
                parsed=urlparse(url)
                host=(parsed.hostname or "").rstrip(".")
                reserved=("example.com","example.org","example.net","localhost","invalid","example","test")
                if not host or any(c.isspace() for c in url) or parsed.port==0:
                    raise ValueError
                if parsed.scheme not in ("http","https") or not parsed.hostname: err(sp+".url","invalid direct URL")
                elif mode=="live" and any(host==r or host.endswith("."+r) for r in reserved):
                    err(sp+".url","placeholder not allowed in live data")
            except ValueError: err(sp+".url","invalid URL")
            sd=date(s,"published_on",sp); ad=date(s,"accessed_on",sp)
            if sd and ad and sd>ad: err(sp+".accessed_on","before publication")
            if ad and retrieved and ad>retrieved: err(sp+".accessed_on","after retrieval")
            if sd and pub and sd==pub: date_match=True
            sc=s.get("source_class")
            if sc not in ("P","C","S"): err(sp+".source_class","expected P, C, or S")
            else: classes.add(sc)
            if sc=="S" and isinstance(s.get("independence_group"),str) and s["independence_group"].strip():
                independent.add(" ".join(s["independence_group"].casefold().split()))
                secondary_urls.add(url.partition("#")[0])
        if pub and not date_match: err(p+".sources","no source published on claimed disclosure date")
        if status=="verified_primary" and "P" not in classes: err(p,"primary evidence missing")
        if status=="attributed_company" and "C" not in classes: err(p,"company evidence missing")
        if status=="corroborated_secondary" and min(len(independent),len(secondary_urls))<2: err(p,"two independent secondary origins required")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger",type=Path)
    parser.add_argument("--allow-synthetic",action="store_true")
    args=parser.parse_args()
    try:
        data=json.loads(args.ledger.read_text(encoding="utf-8"))
        errors=validate(data,args.allow_synthetic)
    except (OSError,UnicodeError,json.JSONDecodeError) as exc:
        errors=[str(exc)]
    if errors:
        print("FAIL (structural only)\n"+"\n".join(errors))
        return 1
    print("PASS: structural checks only; manual source/fact review required.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
