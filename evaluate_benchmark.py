#!/usr/bin/env python3
"""Reproducible hygiene & coverage scorer for the 55-site B2B website contact benchmark."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize 55-site B2B website contact benchmark CSV.")
    parser.add_argument("--csv", type=Path, default=Path("data/benchmark_55_summary.csv"))
    args = parser.parse_args()

    rows = list(csv.DictReader(args.csv.open("r", encoding="utf-8")))
    n = len(rows)
    o_enr = sum(1 for r in rows if r["ours_status"] == "enriched")
    o_clean = sum(1 for r in rows if int(r["ours_clean_emails"]) > 0)
    c_clean = sum(1 for r in rows if int(r["legacy_clean_emails"]) > 0)
    o_tot = sum(int(r["ours_total_emails"]) for r in rows)
    o_junk = sum(int(r["ours_toxic_or_junk"]) for r in rows)
    c_tot = sum(int(r["legacy_total_emails"]) for r in rows)
    c_junk = sum(int(r["legacy_toxic_or_junk"]) for r in rows)
    o_ph = sum(1 for r in rows if int(r["ours_phones"]) > 0)
    c_ph = sum(1 for r in rows if int(r["legacy_phones"]) > 0)
    o_tech = sum(int(r["ours_tech_count"]) for r in rows)

    print(f"Benchmark Sites:            {n}")
    print(f"Ours Enriched:              {o_enr}/{n} ({o_enr*100/n:.1f}%)")
    print(f"Clean B2B Email Sites:      Ours {o_clean}/{n} vs Legacy {c_clean}/{n}")
    print(f"Toxic/Junk Email Pollution: Ours {o_junk}/{o_tot} ({o_junk*100/max(1,o_tot):.1f}%) vs Legacy {c_junk}/{c_tot} ({c_junk*100/max(1,c_tot):.1f}%)")
    print(f"Phone Coverage:             Ours {o_ph}/{n} vs Legacy {c_ph}/{n}")
    print(f"Substantive Tech Tags:      Ours {o_tech} (HTML + Headers + DNS TXT)")


if __name__ == "__main__":
    main()
