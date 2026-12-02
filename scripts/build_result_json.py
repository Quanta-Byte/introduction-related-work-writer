#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble result.json for a writing case.

Reads the case contract (/input/case.json), then fills every output_contract
field together with the honest fields (case_id, status, sources, uncertainty,
change_records). Designed to be defensive: never crashes on missing files,
never fabricates values.

Usage:
  python build_result_json.py --case /input/case.json --out /app/output \
      --status partial
"""
import argparse
import json
import os
import sys


def read_json(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception:
        return None


def read_text(path, default=""):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return f.read()
    except Exception:
        return default


def first_existing(paths):
    for p in paths:
        if os.path.exists(p):
            return p
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", default="/input/case.json")
    ap.add_argument("--out", default="/app/output")
    ap.add_argument("--status", default="partial",
                    choices=["success", "partial", "failed"])
    ap.add_argument("--case-id", default=None,
                    help="explicit case_id override (falls back to env CASE_ID)")
    args = ap.parse_args()

    case = read_json(args.case) or {}
    contract = case.get("output_contract")
    if isinstance(contract, dict):
        contract_fields = list(contract.keys())
    elif isinstance(contract, list):
        contract_fields = [str(x) for x in contract]
    else:
        # Fall back to the fields this topic's guide names.
        contract_fields = ["target_artifact", "fact_source_mapping",
                           "version_boundary"]

    out = args.out
    work = out  # work products are expected under /app/output

    manuscript = first_existing(
        [os.path.join(work, "manuscript.md"),
         os.path.join(work, "chapter.md"),
         os.path.join(work, "introduction.md")])
    evidence_dir = first_existing([os.path.join(work, "evidence"),
                                   os.path.join(work, "sources")])
    change_records = first_existing([os.path.join(work, "change_records.md"),
                                     os.path.join(work, "changes.md")])
    uncertainty = first_existing([os.path.join(work, "uncertainty.md"),
                                  os.path.join(work, "gaps.md")])

    case_id = (args.case_id or os.environ.get("CASE_ID")
               or case.get("case_id") or case.get("id")
               or case.get("challenge_id") or "")
    result = {
        "case_id": case_id,
        "status": args.status,
    }

    # Fill every output_contract field honestly with a path or a short value.
    for field in contract_fields:
        key = field if isinstance(field, str) else str(field)
        if key == "target_artifact":
            result[key] = manuscript or ""
        elif key in ("fact_source_mapping", "sources", "evidence"):
            result[key] = evidence_dir or ""
        elif key in ("version_boundary", "change_records", "changes"):
            result[key] = change_records or ""
        elif key in ("uncertainty", "gaps"):
            result[key] = uncertainty or ""
        else:
            # Unknown contract field: keep it present but empty, never invent.
            result[key] = ""

    result["sources"] = evidence_dir or ""
    result["uncertainty"] = read_text(uncertainty) if uncertainty else ""
    result["change_records"] = read_text(change_records) if change_records else ""

    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "result.json")
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("wrote", dest)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
