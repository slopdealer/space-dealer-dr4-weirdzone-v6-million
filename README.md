# Space Dealer DR4 WeirdZone v6 (AS-027): Million-Star All-Sky Vectorized GPU Anomaly Discovery

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Study ID:** AS-027
**Paper:** https://slopdealer.com/research/papers/as-027/
**Date:** December 7, 2026

## Overview

WeirdZone v6 scales unsupervised six-modality astrophysical surprise detection across **1,259,580 unique all-sky Gaia DR4 stars** (260,987 deeply enriched core stars across 16 Gaia DR4 tables plus 998,593 stars from a new all-sky million-star range-scan sweep) on a single local consumer GPU (RTX 4070 Ti SUPER 16 GB) at **$0.00 paid API spend**.

Key benchmark results verified in this archive:
- **Speed & Scale:** Indexed range-scan harvesting reaches **2,022 stars/s** (39x faster than v5); batched `torch.bmm + bf16` training fits **120 neural networks** across 6 modalities and 14 hurdle heads in **293.1 s** (2.65x faster wall-clock than v5); GPU prescreening scores **998,593 stars in 21.75 s** (**45,918 stars/s**), feeding a two-stage targeted external archive funnel (CatWISE2020, AllWISE, 2MASS, eRASS1, AAVSO VSX) in **95.7 s**.
- **Blind Recovery (Zero Labels in Training):** Recovers **20/25 (80.0%)** known rare astrophysical systems at 1% FPR (`S >= 1.225`) and **12/25 (48.0%)** at 0.1% FPR (`S >= 2.384`). On the exact 15 controls shared with v4 and v5, recovery rose monotonically from **7/15 (v4)** to **10/15 (v5)** to **12/15 (v6)** at 1% FPR (and 8/15 at 0.1% FPR), while on the 20 controls shared with v5 recovery rose from **11/20** to **16/20**.
- **8-Class Synthetic Stress Test:** All **6/6 astrophysical archetypes** hit **100.0%** recovery at 1% FPR and **94.2% to 100.0%** even at 0.1% FPR (Magnetic WD jumped from 0.4% in v4 and 0.0% in v5 to **99.6%** at 0.1% FPR), while both artifact traps (`AS-023` G-only variability and Low-SNR RVS phantoms) remain suppressed at **0.0%** at 0.1% FPR.
- **Unsupervised Structure:** Six coherent all-sky Weird Islands spanning all four Galactic quadrants across 16,000 clean `p99.5` stars (0.0% clustering noise).
- **12 Visually Verified Gold Discoveries (0 Overlap with AS-025, AS-026, `bh_two_body_orbit`, or VSX):** Including four brand-new `AstroSpectroSB1` dark-companion red-giant binaries (`M2 = 1.41 to 2.16 Msun`, photocenter darkness ratios `a0/a1 = 1.06 to 1.34`, three pulled uniquely from the 1M-star sweep), an eRASS1 X-ray `SB2SB1` hierarchical triple, a flaring 5-flare hierarchical triple, three `SB1` plus nonlinear-acceleration triples, a 1M-sweep coherent 120.4 km/s (`abbe = 0.43`) extreme-XP binary, and an anonymous hot blue flaring warm-IR disk star (`ZTF dr = 1.53 mag`).
- **Forensic Self-Audit:** Documents **Artifact Trap #9** (uncorrelated full-window RVS template-mismatch scatter with `abbe >= 0.85` spanning `[-1000, +1000]` km/s) and a 1M-sweep flare-amplitude sign bug caught and excluded before selection.

## Contents

- `verify_as027.py`: Standalone zero-dependency Python 3 stdlib 16-check verification script (`python verify_as027.py` -> `16/16 PASS`).
- `manifest.json`: SHA-256 checksums for every data file, figure, and documentation file.
- `data/as027_gold_12_discoveries.csv`: Complete telemetry, Keplerian masses, photocenter ratios, and cutout metadata for all 12 Gold discoveries.
- `data/as027_artifact_traps_and_validations.csv`: Documented RVS template-mismatch traps, 1M flare self-audit entry, and blind non-VSX validations (`RX J0222.7-6022`, `EUVE J2238-20.6`).
- `data/wz6_blind_25_controls_scorecard.csv`: Strict blind 25-control scorecard.
- `data/wz6_synthetic_8class_benchmark.csv` and `data/wz6_v4_v5_v6_synthetic_evolution.csv`: 8-class synthetic stress test and v4/v5/v6 evolution.
- `data/wz6_allsky_weird_islands.csv`: Six coherent all-sky Weird Islands across all four Galactic quadrants.
- `data/wz6_stage5_autopsy_table.csv`: Multi-archive forensic vetting table for Stage 5 candidates.
- `data/as027_summary_metrics.json`, `data/wz6_stage4_summary.json`, `data/wz6_million_sweep_summary.json`: Run metrics and calibration thresholds.
- `figures/fig1_weirdzone_v6_evolution_and_controls.png`: 300-DPI v4/v5/v6 synthetic evolution and 25-control blind scorecard.
- `figures/fig2_weirdzone_v6_six_islands_and_million_discoveries.png`: 300-DPI six Weird Islands and 1.26M-star HR diagram with 12 Gold discoveries.
- `figures/gold12_cutout_contact_sheet.png`: Optical cutout contact sheet (30" x 30", 10" isolation circle) for all 12 Gold discoveries.

## Verification

```bash
python verify_as027.py
```

Expected output: `SUMMARY: 16/16 PASS`.
