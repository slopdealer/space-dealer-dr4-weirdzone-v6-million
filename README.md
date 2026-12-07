# Four Dark AstroSpectroSB1 Red-Giant Binaries, Six Hierarchical Triples, and Six All-Sky Weird Islands Across 1.26 Million Gaia DR4 Stars (`AS-027`)

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-027` | **Live Paper:** https://slopdealer.com/research/papers/as-027/ | **Date:** December 7, 2026

## Plain Summary: What We Found

Expanding our multi-table Gaia DR4 survey past one million all-sky stars (`1,259,580` unique sources spanning `16` Gaia DR4 tables, including radial-velocity epoch statistics, nonlinear astrometric accelerations, multiple-star hierarchical orbits, photometric flaring stars, and emission-line diagnostics) uncovers **12 visually verified, brand-new non-VSX astrophysical discoveries** (strictly zero overlap with `AS-020`, `AS-025`, `AS-026`, or `gaiadr4.bh_two_body_orbit`), separates **six coherent all-sky Weird Islands** (`0.0%` clustering noise), and documents **Artifact Trap #9** in Gaia DR4 radial-velocity variability:

- **Four completely dark `AstroSpectroSB1` red-giant binaries (`M_2 = 1.41-2.16 M_sun`):** Combining Gaia DR4's joint astrometric+spectroscopic orbital inclinations with exact photocenter darkness ratios (`a_0/a_1 = 1.06-1.34`, meaning the companion contributes essentially zero optical light) isolates four unstudied red-giant orbits (`DR4 5692552132327647104`, `141718424526008704`, `5711670577948454528`, and `504849044591964288`; three pulled uniquely from the 1-million-star sweep) whose invisible companions sit squarely in the neutron-star and lower mass-gap mass range.
- **Six bright hierarchical triples and `eRASS1` X-ray / flaring accelerators (`G = 10.8-13.7`):** Led by `SB2SB1` triple `TYC 8148-729-1` (`DR4 5513105856072463616`) matched within `0.5"` in `eROSITA eRASS1` soft X-rays, high-mass-function `SB2SB1` triple `TYC 8225-739-1`, three inner-`SB1` binaries accelerating at `36-196 sigma` under wide outer companions, and a `5`-flare + `55 d` `SB1` + `1,376 d` outer-orbit triple (`UCAC4 734-072888`).
- **Two multi-modality 1M-sweep and flaring-disk discoveries:** High-latitude extreme-XP star `LSPM J1029+5329` (`DR4 848831124197763072`) showing a coherent `120.4 km/s` (`abbe = 0.43`) epoch-RV swing not yet fitted in `nss_two_body_orbit`, and anonymous hot blue flaring warm-IR disk star `DR4 465901082862605952` (`W1 - W3 = +2.77 mag`, `ZTF dr = 1.53 mag`).
- **Six all-sky Weird Islands & Artifact Trap #9:** Residual-space clustering splits out a brand-new `100.0%` non-VSX compact hypervelocity white-dwarf island (Island 4), while RV forensics exposes uncorrelated full-window RVS template-mismatch scatter (`abbe_rv >= 0.85`) and transparently documents a self-audited 1M-sweep flare-amplitude sign bug excluded prior to selection.

---

## Key Discoveries & Figures

| Discovery Group | Gaia DR4 Source IDs | Key Verified Observables |
| :--- | :--- | :--- |
| **4 Dark `AstroSpectroSB1` Red-Giant Binaries** | `5692552132327647104`, `141718424526008704`, `5711670577948454528`, `504849044591964288` | `G = 13.0-13.9`, `P = 715-1,326 d`, `gof = -0.52` to `-0.10`, `a_0/a_1 = 1.06-1.34`, exact `M_2 = 1.41-2.16 M_sun` (`0` SIMBAD refs; `3` from 1M sweep) |
| **6 Hierarchical Triples & Accelerators** | `4631496645276178048`, `5513105856072463616`, `5349715541970463616`, `1836066637519099008`, `4503161235769647104`, `2177446959071525632` | Bright `G = 10.8-13.7`; `0.5"` `eRASS1` X-ray `SB2SB1` triple (`5513105856072463616`); `36-196 sigma` outer accelerations; `5`-flare triple |
| **Coherent RV Extreme-XP Binary (1M Sweep)** | `848831124197763072` (`LSPM J1029+5329`) | `G = 13.90`, `b = +52.9 deg`, `S = 5.01`, `120.4 km/s` RV swing (`abbe = 0.43`, `50` epochs, `SNR = 24.0`) + XP outlier |
| **Hot Blue Flaring Warm-IR Disk Star** | `465901082862605952` | `G = 16.32`, `BP-RP0 = +0.06`, `2` Gaia flares (`-0.47 mag`), `ZTF dr = 1.53 mag`, `W1 - W3 = +2.77 mag` (`15` W3 frames), `0` SIMBAD refs |

![AS-027 Six All-Sky Weird Islands and 1.26M-Star Discovery Showcase](figures/fig2_weirdzone_v6_six_islands_and_million_discoveries.png)

![AS-027 Gold 12 Visually Verified Optical Cutout Contact Sheet](figures/gold12_cutout_contact_sheet.png)

---

## Method & Validation

To scale cleanly past one million stars on a single local workstation (`RTX 4070 Ti SUPER 16 GB`, `$0.00` paid API spend), WeirdZone v6 combines 4-worker indexed `source_id` range-scans (`2,022 stars/s`, `39x` faster than v5) with `120` vectorized `torch.bmm + bf16` neural networks across `6` modalities (adding `M6_RV_VARI_SB1`) and `14` hurdle survival heads (`293.1 s` training, `45,918 stars/s` GPU scoring, `95.7 s` two-stage external archive funnel, and `8` upfront artifact vetoes masking `115,471` phantom RVs):

- **Blind Real-Control Recovery:** Recovers **`20/25` (`80.0%`)** known exotics at `1%` FPR and `12/25` at `0.1%` FPR (shared 15 v4/v5/v6 controls rising monotonically `7/15 -> 10/15 -> 12/15`; shared 20 v5/v6 controls rising `11/20 -> 16/20`), unlocking `Gaia-BH4`, `2M0521+4359`, `TV Col`, `EX Hya`, and `AE Aqr`.
- **8-Class Synthetic Stress Test (`4,000` injections):** All **`6/6` astrophysical archetypes hit `100.0%` at `1%` FPR and `94.2%-100.0%` even at `0.1%` FPR** (`6_MagWD` surging from `0.0%` in v5 to `99.6%` at `0.1%` FPR), while both artifact traps (`AS-023` G-only and Low-SNR RVS phantoms) remain at `0.0%` at `0.1%` FPR.

![AS-027 Synthetic Stress Test Evolution and 25-Control Blind Scorecard](figures/fig1_weirdzone_v6_evolution_and_controls.png)

---

## Reproduce & Verify

Run the standalone zero-dependency Python 3 verifier to validate every dataset, figure, metric, and SHA-256 checksum in `manifest.json`:

```bash
python verify_as027.py
```

Expected output: `SUMMARY: 16/16 PASS`.

Key files:
- `data/as027_gold_12_discoveries.csv`: Complete telemetry, Keplerian masses, photocenter ratios, and cutout metadata for all 12 Gold discoveries.
- `data/as027_artifact_traps_and_validations.csv`: Artifact Trap #9 receipts, 1M flare self-audit record, and blind non-VSX validations (`RX J0222.7-6022`, `EUVE J2238-20.6`).
- `data/wz6_allsky_weird_islands.csv`, `data/wz6_blind_25_controls_scorecard.csv`, `data/wz6_synthetic_8class_benchmark.csv`, and `data/wz6_v4_v5_v6_synthetic_evolution.csv`.

---

## What Comes Next & How to Follow Up

Eleven of our twelve Gold discoveries are brighter than `G = 13.9`, making them straightforward targets for 1-2 m optical and near-IR spectrographs:
1. **Testing the four dark red-giant binaries for single neutron stars vs. inner pairs:** A bright red giant outshines a close pair of `~0.8-1.0 M_sun` main-sequence stars by more than 5 magnitudes, so high-resolution spectra (checking for blue/UV excess or composite lines) plus targeted X-ray/radio observations of `DR4 5692552132327647104`, `141718424526008704`, `5711670577948454528`, and `504849044591964288` are the cleanest decisive test.
2. **Spectroscopic orbits for the multi-modality discoveries:** Follow-up radial velocities on `LSPM J1029+5329` (`DR4 848831124197763072`, `120.4 km/s` unfitted swing), `eRASS1` X-ray triple `TYC 8148-729-1` (`DR4 5513105856072463616`), and flaring blue warm-disk star `DR4 465901082862605952` (`ZTF dr = 1.53 mag`) will nail down their orbital periods and accretion states.

For full discussions and prior-art attributions, read the live paper at [slopdealer.com/research/papers/as-027](https://slopdealer.com/research/papers/as-027/).
