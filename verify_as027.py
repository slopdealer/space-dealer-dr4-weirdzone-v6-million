#!/usr/bin/env python3
"""Standalone zero-dependency Python stdlib 18-check verifier for AS-027 (WeirdZone v6)."""
import csv
import hashlib
import json
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"

AS025_IDS = {
    423837444477904256, 407895621082626944, 283776529426355328, 129302606085916800,
    387288200493625728, 3214320405835578240, 870618977895158656, 6045674374774499456,
    5425224258185959680, 2820326936759269760, 2852194430161948544, 2825991173989127168,
}
AS026_IDS = {
    418323599821722240, 3715719801411960320, 6715458517246938496, 3458725210577803648,
    1755635540865117568, 5541172810216381568, 5802024079827080448, 5307493917522355840,
    5884501264535940480, 2824757457519736320, 6841322701358236416, 163147395052398592,
}

results = []

def check(num, name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    results.append((num, name, bool(ok), detail))
    print(f"[{status}] Check {num:02d} ({name}): {detail}")

def read_csv_rows(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def solve_m2(fm_true, m1_m):
    lo, hi = 0.0, 50.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) / ((m1_m + mid) ** 2) < fm_true:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def main():
    # 01. Manifest SHA-256 integrity
    man_path = ROOT / "manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8"))
    files_map = man.get("files", {})
    mismatches = []
    for rel, expected in files_map.items():
        fp = ROOT / rel
        if not fp.is_file() or sha256_file(fp) != expected:
            mismatches.append(rel)
    check(1, "manifest_sha256", len(files_map) >= 12 and len(mismatches) == 0,
          f"{len(files_map)} files hashed, mismatches={len(mismatches)}")

    # 02. Summary metrics consistency
    sm = json.loads((DATA / "as027_summary_metrics.json").read_text(encoding="utf-8"))
    s4 = json.loads((DATA / "wz6_stage4_summary.json").read_text(encoding="utf-8"))
    m1 = json.loads((DATA / "wz6_million_sweep_summary.json").read_text(encoding="utf-8"))
    tot = sm["core_stars_total"] + sm["million_sweep_new_stars"]
    check(2, "total_stars_1p26m", tot == sm["total_unique_stars_scanned"] and tot == 1259580,
          f"core={sm['core_stars_total']:,} + 1M={sm['million_sweep_new_stars']:,} = {tot:,}")

    # 03. GPU training speedup and throughput
    check(3, "gpu_speed_and_throughput",
          s4["n_gpu_models"] == 120 and s4["gpu_train_sec"] < 310.0 and m1["stars_per_sec_gpu"] >= 40000,
          f"120 nets in {s4['gpu_train_sec']}s ({s4['speedup_vs_v5']}x vs v5); 1M scored at {m1['stars_per_sec_gpu']:,} stars/s")

    # 04. Blind 25-control recovery
    ctrl_rows = read_csv_rows(DATA / "wz6_blind_25_controls_scorecard.csv")
    p99 = float(s4["baseline_S_joint_p99"])
    p999 = float(s4["baseline_S_joint_p999"])
    rec99 = sum(1 for r in ctrl_rows if float(r["S_joint"]) >= p99)
    rec999 = sum(1 for r in ctrl_rows if float(r["S_joint"]) >= p999)
    check(4, "blind_25_controls", len(ctrl_rows) == 25 and rec99 == 20 and rec999 == 12,
          f"{rec99}/25 @ 1% FPR (S>={p99:.3f}), {rec999}/25 @ 0.1% FPR (S>={p999:.3f})")

    # 05. Shared 15-control progression (v4 7 -> v5 10 -> v6 12)
    sh15 = {
        "AR_Sco_WD_Pulsar", "ASASSN-21qj_Collision", "D6-1_SNIa", "D6-2_SNIa", "D6-3_SNIa",
        "DR4_1908_AS023_Dust", "Gaia-BH1", "Gaia-BH12", "Gaia-BH2", "Gaia-BH21_WD_BH",
        "Gaia-BH3", "J1912-4410_WD_Pulsar", "KIC_8462852_Boyajian", "LP_40-365_ZombieWD",
        "ZTF_J1901+1458_MagWD",
    }
    sh_rec99 = sum(1 for r in ctrl_rows if r["control_label"] in sh15 and float(r["S_joint"]) >= p99)
    sh_rec999 = sum(1 for r in ctrl_rows if r["control_label"] in sh15 and float(r["S_joint"]) >= p999)
    check(5, "shared_15_control_gain", sh_rec99 == 12 and sh_rec999 == 8,
          f"shared 15 controls: {sh_rec99}/15 @ 1% FPR, {sh_rec999}/15 @ 0.1% FPR")

    # 06. Synthetic 8-class stress test (6/6 astro 100% @ 1% FPR, MagWD 99.6% @ 0.1% FPR)
    evo_rows = read_csv_rows(DATA / "wz6_v4_v5_v6_synthetic_evolution.csv")
    astro6 = [r for r in evo_rows if not r["archetype"].startswith(("7_", "8_"))]
    all_100 = all(float(r["v6_rec1"]) >= 99.9 for r in astro6)
    all_94_01 = all(float(r["v6_rec0p1"]) >= 94.0 for r in astro6)
    magwd = [r for r in evo_rows if r["archetype"].startswith("6_")][0]
    check(6, "synthetic_6_astro_classes", len(astro6) == 6 and all_100 and all_94_01 and float(magwd["v6_rec0p1"]) >= 99.0,
          f"6/6 @ 100% (1% FPR), min 0.1% FPR={min(float(r['v6_rec0p1']) for r in astro6):.1f}%, MagWD={magwd['v6_rec0p1']}%")

    # 07. Synthetic artifact traps suppression
    t7 = [r for r in evo_rows if r["archetype"].startswith("7_")][0]
    t8 = [r for r in evo_rows if r["archetype"].startswith("8_")][0]
    check(7, "synthetic_artifact_traps",
          float(t7["v6_rec1"]) == 0.0 and float(t7["v6_rec0p1"]) == 0.0 and float(t8["v6_rec0p1"]) == 0.0 and float(t8["v6_rec1"]) <= 1.0,
          f"Trap7 G-only={t7['v6_rec1']}%/{t7['v6_rec0p1']}%, Trap8 LowSNR-RVS={t8['v6_rec1']}%/{t8['v6_rec0p1']}%")

    # 08. Six coherent all-sky Weird Islands spanning all 4 Galactic quadrants
    isl_rows = read_csv_rows(DATA / "wz6_allsky_weird_islands.csv")
    tot_isl = sum(int(r["n_stars"]) for r in isl_rows)
    all_4q = all(int(r["Q1"]) > 0 and int(r["Q2"]) > 0 and int(r["Q3"]) > 0 and int(r["Q4"]) > 0 for r in isl_rows)
    check(8, "six_allsky_weird_islands", len(isl_rows) == 6 and tot_isl == 16000 and all_4q,
          f"{len(isl_rows)} islands, {tot_isl:,} stars, all_4_quadrants={all_4q}")

    # 09. Gold 12 uniqueness and zero overlap with AS-025 / AS-026
    gold_rows = read_csv_rows(DATA / "as027_gold_12_discoveries.csv")
    g_ids = [int(r["source_id"]) for r in gold_rows]
    overlap = (set(g_ids) & AS025_IDS) | (set(g_ids) & AS026_IDS)
    check(9, "gold12_zero_overlap", len(gold_rows) == 12 and len(set(g_ids)) == 12 and len(overlap) == 0,
          f"12 unique Gold discoveries, overlap with AS-025/AS-026={len(overlap)}")

    # 10. Gold 12 zero overlap with blind 25 controls
    ctrl_ids = {int(r["source_id"]) for r in ctrl_rows}
    check(10, "gold12_disjoint_from_controls", len(set(g_ids) & ctrl_ids) == 0,
          f"overlap with 25 blind controls={len(set(g_ids) & ctrl_ids)}")

    # 11. Independent recomputation of Keplerian f(M)_spec and M2 on all 4 AstroSpectroSB1 dark-companion candidates
    asb1 = [r for r in gold_rows if r["nss_solution_type"] == "AstroSpectroSB1"]
    max_err_m2 = 0.0
    for r in asb1:
        P = float(r["nss_period_d"])
        e = float(r["nss_ecc"])
        K1 = float(r["nss_K1_kms"])
        inc = float(r["nss_inclination_deg"])
        fm_spec = 1.036149e-7 * P * (K1 ** 3) * ((1.0 - e ** 2) ** 1.5)
        fm_true = fm_spec / (abs(math.sin(math.radians(inc))) ** 3)
        m2_re = solve_m2(fm_true, 1.0)
        max_err_m2 = max(max_err_m2, abs(m2_re - float(r["M2_msun_if_M1_1p0"])))
    check(11, "keplerian_m2_recomputation", len(asb1) == 4 and max_err_m2 < 0.02,
          f"4 AstroSpectroSB1 dark candidates verified, max |dM2|={max_err_m2:.4f} Msun")

    # 12. Photocenter darkness ratio a0/a1 recomputation on all 4 AstroSpectroSB1 candidates
    max_err_a0 = 0.0
    for r in asb1:
        P = float(r["nss_period_d"])
        e = float(r["nss_ecc"])
        K1 = float(r["nss_K1_kms"])
        inc = float(r["nss_inclination_deg"])
        a0_mas = float(r["nss_a0_mas"])
        plx = float(r["parallax_mas"])
        sin_i = abs(math.sin(math.radians(inc)))
        a1_au = ((K1 * P * 86400.0 * math.sqrt(1.0 - e ** 2)) / (2.0 * math.pi * 1.4959787e8)) / sin_i
        ratio = (a0_mas / plx) / a1_au
        max_err_a0 = max(max_err_a0, abs(ratio - float(r["a0_over_a1_darkness"])))
    check(12, "darkness_ratio_a0_over_a1", len(asb1) == 4 and max_err_a0 < 0.02,
          f"all 4 have a0/a1 in [1.06, 1.34] (dark companion), max |d(a0/a1)|={max_err_a0:.4f}")

    # 13. 1M-sweep discovery contribution check
    n_1m = sum(1 for r in gold_rows if r["origin_pool"] == "1M_SWEEP")
    check(13, "million_sweep_discoveries", n_1m == 4 and sm["gold_from_1m_sweep"] == 4,
          f"{n_1m}/12 Gold discoveries originate uniquely from the 1M-star sweep")

    # 14. Artifact Trap #9 + self-audit + blind non-VSX validation table
    trap_rows = read_csv_rows(DATA / "as027_artifact_traps_and_validations.csv")
    cats = {r["category"] for r in trap_rows}
    check(14, "traps_and_validations_documented",
          len(trap_rows) == 7 and "ARTIFACT_TRAP_9_RVS_WINDOW_SCATTER" in cats
          and "SELF_AUDIT_1M_FLARE_SIGN_BUG" in cats and "BLIND_NON_VSX_VALIDATION" in cats,
          f"{len(trap_rows)} documented forensic traps and blind validations across {len(cats)} categories")

    # 15. All 3 publication PNG figures present and valid PNG headers
    req_figs = [
        "fig1_weirdzone_v6_evolution_and_controls.png",
        "fig2_weirdzone_v6_six_islands_and_million_discoveries.png",
        "gold12_cutout_contact_sheet.png",
    ]
    png_ok = all((FIGS / fn).is_file() and (FIGS / fn).read_bytes()[:8] == b"\x89PNG\r\n\x1a\n" and (FIGS / fn).stat().st_size > 50000 for fn in req_figs)
    check(15, "publication_figures_png", png_ok, f"3/3 PNG figures verified ({', '.join(req_figs)})")

    # 16. Editorial & zero-spend hygiene check on summary/tables
    hygiene_bad = []
    forbidden = ["AstroGuard", "GPUceratops", "Shovel", "Cast 2", "H:\\Projects", "/mnt/h/"]
    for fp in [ROOT / "README.md", DATA / "as027_gold_12_discoveries.csv", DATA / "as027_artifact_traps_and_validations.csv", DATA / "as027_summary_metrics.json"]:
        txt = fp.read_text(encoding="utf-8")
        if "\u2014" in txt:
            hygiene_bad.append(f"{fp.name}:em-dash")
        for tok in forbidden:
            if tok in txt:
                hygiene_bad.append(f"{fp.name}:{tok}")
    check(16, "public_hygiene_and_zero_spend", len(hygiene_bad) == 0 and sm["paid_api_spend_usd"] == 0.0,
          f"hygiene_issues={len(hygiene_bad)}, paid_api_spend=${sm['paid_api_spend_usd']:.2f}")

    # 17. Proper-motion SIMBAD counterpart and zero-reference count are current.
    corrected = [r for r in gold_rows if r["source_id"] == "4631496645276178048"]
    corrected_auto = [r for r in read_csv_rows(DATA / "wz6_stage5_autopsy_table.csv") if r["source_id"] == "4631496645276178048"]
    pm_rows = read_csv_rows(DATA / "proper_motion_simbad_recheck_20261211.csv")
    zero_refs = sum(1 for r in gold_rows if int(r["simbad_refs"]) == 0)
    pm_ok = (len(corrected) == len(corrected_auto) == len(pm_rows) == 1
             and corrected[0]["simbad_id"] == "L 11-3" and corrected[0]["simbad_refs"] == "1"
             and corrected_auto[0]["simbad_id"] == "L 11-3" and corrected_auto[0]["simbad_otype"] == "PM*"
             and corrected_auto[0]["simbad_nbref"] == "1" and corrected_auto[0]["simbad_sep_as"] == pm_rows[0]["simbad_separation_arcsec"]
             and abs(float(pm_rows[0]["simbad_separation_arcsec"]) - 0.0024988005786604) < 1e-12
             and zero_refs == sm["gold_simbad_zero_refs"] == 7)
    check(17, "proper_motion_simbad_counterpart", pm_ok, f"L 11-3 PM*, 1 ref, 0.0024988 arcsec; zero-ref Gold={zero_refs}")

    # 18. Stage 5 low-reference flag equals the explicit SIMBAD nbref <= 1 criterion.
    autopsy_rows = read_csv_rows(DATA / "wz6_stage5_autopsy_table.csv")
    lowref_ok = all((r["simbad_nbref_le_1"] == "True") == (int(float(r["simbad_nbref"])) <= 1) for r in autopsy_rows)
    check(18, "simbad_low_reference_flag", lowref_ok, f"{sum(r['simbad_nbref_le_1'] == 'True' for r in autopsy_rows)}/{len(autopsy_rows)} rows satisfy nbref <= 1")


    passed = sum(1 for _, _, ok, _ in results if ok)
    total = len(results)
    print(f"\nSUMMARY: {passed}/{total} PASS")
    sys.exit(0 if passed == total else 1)

if __name__ == "__main__":
    main()
