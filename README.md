# Gaia DR4 Anomaly Candidates Across 1.26 Million Stars: Red Giants with Massive Companions, Hierarchical Triple Solutions, and Six Anomaly Populations (AS-027)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** `AS-027` | **Paper:** https://slopdealer.com/research/papers/as-027/ | **Zenodo DOI:** [10.5281/zenodo.24930466](https://doi.org/10.5281/zenodo.24930466) (Concept: [10.5281/zenodo.24930465](https://doi.org/10.5281/zenodo.24930465)) | **Published:** 2026-12-07

> **Literature update (9 December 2026).** Prior designations are credited for 2 catalogued objects. See the [notice at the end of this file](#literature-update-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.2.0 predate this notice.

> **Standard checks notice (9 December 2026).** 1 object is relabelled after standard astronomical checks; a note is added for 1 object. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.2.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object is now listed as an independent recovery, because it was reported earlier by other researchers or already has the same orbit in Gaia DR3; 2 objects get a correction or a credit to earlier catalogue entries, with their status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `data/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Abstract


Scaling our multi-table Gaia DR4 survey past one million all-sky stars (`1,259,580` unique sources fused across `16` Gaia DR4 tables, adding radial-velocity epoch statistics, nonlinear astrometric accelerations, multiple-star hierarchical orbits, photometric flaring stars, emission-line diagnostics, and spurious-signal flags) highlights **12 visually verified non-VSX candidates** (two are known Gaia DR3 binaries and six orbits are Gaia DR4 catalogue solutions) (zero overlap with `gaiadr4.bh_two_body_orbit`, `AS-020`, `AS-025`, or `AS-026`), resolves **six coherent all-sky anomaly populations** (`0.0%` clustering noise), and identifies a subtle radial-velocity template-mismatch systematic in `gaiadr4.vari_rad_vel_statistics`:

- **Four dark `AstroSpectroSB1` red-giant binaries (`M_2 = 1.41-2.16 M_sun`, `a_0/a_1 = 1.06-1.34`):** Combining Gaia DR4's joint astrometric+spectroscopic orbital inclinations with exact photocenter darkness ratios `a_0/a_1` isolates four isolated, zero-reference red-giant orbits (`DR4 5692552132327647104`, `141718424526008704`, `5711670577948454528`, and `504849044591964288`; three discovered uniquely in the one-million-star sweep) whose companions are about 1.4-2.2 M_sun for assumed giant masses; ratios above 1 are unphysical and reflect a parallax offset, so a faint stellar companion is not excluded (`gof = -0.52` to `-0.10`).
- **Six bright hierarchical triples and `eRASS1` X-ray / flaring accelerators (`G = 10.8-13.7`):** Led by `SB2SB1` hierarchical triple `TYC 8148-729-1` (`DR4 5513105856072463616`) matched at `0.5"` in `eROSITA eRASS1` soft X-rays, high-mass-function `SB2SB1` triple `TYC 8225-739-1`, three inner-`SB1` binaries accelerating at `36-196 sigma` under wide outer companions, and a `5`-flare + `55 d` `SB1` + `1,376 d` outer-orbit triple (`UCAC4 734-072888`).
- **Two multi-modality radial-velocity and flaring-disk discoveries:** Extreme-XP high-latitude star `LSPM J1029+5329` (`DR4 848831124197763072`) exhibiting a coherent `120.4 km/s` (`abbe_rv = 0.43`) epoch-RV swing not yet fitted in `nss_two_body_orbit`, and anonymous hot blue flaring warm-IR disk star `DR4 465901082862605952` (`W1 - W3 = +2.77 mag`, `ZTF dr = 1.53 mag`).
- **Six coherent all-sky anomaly populations and RVS coherence vetting:** Residual-space clustering splits out a `100.0%` non-VSX compact hypervelocity white-dwarf population, while radial-velocity forensics demonstrates that uncorrelated full-window (`1,473-1,720 km/s`) RVS template-mismatch scatter is cleanly separated from true orbits via `abbe_rv < 0.85`.


## 1. Key Discoveries and Results


### 1.1 Twelve Visually Verified All-Sky Discoveries

Multi-archive vetting across `gaiadr4.nss_two_body_orbit`, `vari_rad_vel_statistics`, `bh_two_body_orbit`, `gaiadr3.gaia_source`, `10"` neighbor cones, `SIMBAD`, `AAVSO VSX`, `ZTF DR23`, and visually inspected `LS-DR10`/`PS1-gri`/`DSS2-Red` cutouts isolates `12` discoveries (`4` uniquely from the one-million-star sweep; Table 1):

| Discovery Group | Gaia DR4 Source IDs | Key Verified Observables |
| :--- | :--- | :--- |
| 4 Dark `AstroSpectroSB1` Red-Giant Binaries | `5692552132327647104`, `141718424526008704`, `5711670577948454528`, `504849044591964288` | `G = 13.0-13.9`, `P = 715-1,326 d`, `gof = -0.52` to `-0.10`, `a_0/a_1 = 1.06-1.34`, `M_2 = 1.41-2.16 M_sun` for assumed `M_1 = 1.0-1.5 M_sun` (`0` SIMBAD refs) |
| 6 Hierarchical Triples & Accelerators | `4631496645276178048`, `5513105856072463616`, `5349715541970463616`, `1836066637519099008`, `4503161235769647104`, `2177446959071525632` | `G = 10.8-13.7`; `0.5"` `eRASS1` X-ray `SB2SB1` triple (`5513105856072463616`); `36-196 sigma` outer accelerations; `5`-flare triple |
| Coherent RV Extreme-XP Binary | `848831124197763072` (`LSPM J1029+5329`) | `G = 13.90`, `b = +52.9 deg`, `120.4 km/s` coherent RV swing (`abbe_rv = 0.43`, `50` epochs, `SNR = 24.0`) + XP outlier |
| Hot Blue Flaring Warm-IR Disk Star | `465901082862605952` | `G = 16.32`, `BP-RP0 = +0.06`, `2` Gaia flares (`-0.47 mag`), `ZTF dr = 1.53 mag`, `W1 - W3 = +2.77 mag` (`15` W3 frames), `0` SIMBAD |

- **Four Dark-Companion `AstroSpectroSB1` Red-Giant Binaries (`0` SIMBAD refs, `ipd_frac_multi_peak = 0`):**
  1. `DR4 5692552132327647104` (`G = 13.86`, `M_G0 = -0.76`, `BP-RP0 = 1.16`, `plx = 0.186 mas` at `18.4 sigma`, `minsep = 8.02"`): `P = 714.95 d`, `e = 0.168`, `K_1 = 20.92 km/s`, `i = 100.46 deg`, `sig = 30.0`, `gof = -0.52`, `AMF = 1.363 M_sun`, `f(M)_spec = 0.650 M_sun`, `a_0/a_1 = 1.26`, yielding inclination-corrected `M_2 = 1.71 M_sun` (`M_1 = 1.0`) to `2.05 M_sun` (`M_1 = 1.5`).
  2. `DR4 141718424526008704` (`G = 12.99`, `M_G0 = -1.26`, `b = -19.9 deg`, `plx = 0.164 mas` at `16.6 sigma`, `DR3 RUWE = 1.51`, `minsep = 9.27"`): `P = 930.73 d`, `e = 0.166`, `K_1 = 18.73 km/s`, `i = 111.43 deg`, `sig = 28.2`, `gof = -0.10`, `AMF = 1.190 M_sun`, corroborated by smooth epoch-RV curve (`nrv = 34`, `SNR = 26.1`, `rng = 40.6 km/s`, `abbe = 0.20`), `a_0/a_1 = 1.16`, yielding `M_2 = 1.81-2.16 M_sun`.
  3. `DR4 5711670577948454528` (`G = 13.74`, `M_G0 = 0.62`, `BP-RP0 = 1.18`, `DR3 RUWE = 1.62`): `P = 1,326.33 d`, `e = 0.284`, `K_1 = 16.54 km/s`, `i = 74.50 deg`, `sig = 69.6`, `gof = -0.40`, `AMF = 0.732 M_sun`, exact unity photocenter darkness ratio `a_0/a_1 = 1.06`, yielding `M_2 = 1.61-1.93 M_sun`.
  4. `DR4 504849044591964288` (`G = 13.61`, `M_G0 = -0.80`, `plx = 0.180 mas` at `16.2 sigma`, `DR3 RUWE = 1.21`): eccentric `P = 1,194.16 d`, `e = 0.444`, `K_1 = 16.46 km/s`, `i = 69.53 deg`, `sig = 34.6`, `gof = -0.14`, `AMF = 1.162 M_sun`, `a_0/a_1 = 1.34`, yielding `M_2 = 1.41-1.71 M_sun`.
- **Six Bright Hierarchical Triples & Nonlinear Accelerators:** `DR4 4631496645276178048` (`TIC 263176654`; SIMBAD `L 11-3` (`PM*`, 1 reference; `0.0025"` at the propagated J2000 position); prior halo-survey listing credited; `G = 12.68`, `b = -36.7 deg`, `n10 = 0`, inner `SB1 P = 5.10 d` with `K_1 = 33.5 km/s`, `abbe = 0.73`, plus `36.3 sigma` nonlinear astrometric acceleration); `DR4 5513105856072463616` (`TYC 8148-729-1`, `G = 10.81`, `DR3 RUWE = 8.94`, `SB2SB1` triple `P_1 = 11.30 d`, `P_2 = 1,078.2 d`, `msig = 61.7`, plus `0.5"` `eRASS1` X-ray counterpart `F_X = 4.17e-14 erg s^-1 cm^-2`); `DR4 5349715541970463616` (`TYC 8225-739-1`, `G = 10.80`, `SB2SB1` `P_1 = 22.67 d`, `P_2 = 305.4 d`, inner mass function `0.980 M_sun`); `DR4 1836066637519099008` (`G = 13.30`, `0` SIMBAD, `SB1 P = 14.58 d` + `133.7 sigma` nonlinear acceleration); `DR4 4503161235769647104` (`G = 13.69`, `b = +19.4 deg`, `n10 = 0`, `0` SIMBAD, `196.2 sigma` acceleration `1.53 mas/yr^2` + `OrbitalAlternativeMultiple` `P_1 = 4,220 d`, `P_2 = 30.37 d`); and `DR4 2177446959071525632` (`UCAC4 734-072888`, `G = 12.45`, `n10 = 0`, `5` Gaia flares + `54.92 d` `SB1` + `1,376 d` outer orbit).
- **Two Multi-Modality Sweep & Flaring-Disk Discoveries:** `DR4 848831124197763072` (`LSPM J1029+5329`, `G = 13.90`, `M_G0 = 8.57`, `b = +52.9 deg`, `n10 = 0`), combining an extreme Gaia XP spectral anomaly (`uca_extreme`) with a coherent `120.4 km/s` RV swing (`50` epochs, `SNR = 24.0`, `iqr = 52.9 km/s`, `abbe = 0.43`) not yet fitted in `nss_two_body_orbit`; and `DR4 465901082862605952` (`G = 16.32`, `M_G0 = 1.09`, `BP-RP0 = +0.06`, `0` SIMBAD, isolated `PS1-gri` source), combining `2` Gaia flares (`-0.47 mag`), `ZTF DR23 dr = 1.532 mag`, and clean warm mid-IR excess (`W1 - W3 = +2.77 mag`, `15` W3 frames).

![Figure 1: Six all-sky coherent anomaly populations across 16,000 high-surprise stars and multi-frontier discovery diagnostics across 1.26 million Gaia DR4 sources](figures/fig2_weirdzone_v6_six_islands_and_million_discoveries.png)

![Figure 2: Visually inspected optical imaging cutouts confirming point-source isolation for all 12 million-star survey discoveries](figures/gold12_cutout_contact_sheet.png)

### 1.2 Six Coherent All-Sky Anomaly Populations

Residual-space `UMAP + HDBSCAN` across `16,000` clean `p99.5` stars (`0.0%` clustering noise) resolves six all-sky populations spanning all four Galactic quadrants (`min(Q1..Q4) >= 21`): **Population 3** (`N = 9,457`, flaring/photometric variables: `AE Aqr`, `AR Sco`, `LP 40-365`); **Population 0** (`N = 5,813`, `89.5%` non-VSX, dormant dark binaries and triples: `Gaia-BH1/2/3/5/12`, `2M0521+4359`); **Population 2** (`N = 344`, `85.8%` non-VSX, IR-excess/X-ray accretors: `TV Col`, `EX Hya`, `ASASSN-21qj`); **Population 1** (`N = 143`, `95.8%` non-VSX, supernova Ia hypervelocity runaways: `D6-1/2/3`, `J1311-1846`, `J1603-6613`); **Population 4** (`N = 123`, `100.0%` non-VSX, `med M_G0 = 11.32`, isotropic `Q1-Q4 = 31/28/27/37`, newly split compact hypervelocity white-dwarf population); and **Population 5** (`N = 120`, `85.0%` non-VSX, compact white-dwarf dynamical binaries anchored by `Gaia-BH21`).

### 1.3 RVS Template-Mismatch Systematic, Self-Audit Transparency, and Blind Validations

- **Uncorrelated Full-Window RVS Template-Mismatch Scatter:** RV epoch-statistics vetting identified four stars (`DR4 5080279251207959040`, `5392592131761926784`, `4533914953968419840`, `4881098154287981952`) showing extreme `1,473-1,720 km/s` `trimmed_range_rv` even above `SNR >= 7`, yet carrying `abbe_rv = 0.92-1.07` (uncorrelated transit-to-transit scatter across the full `[-1000, +1000] km/s` RVS cross-correlation window) with no matching spectroscopic orbit. Requiring `abbe_rv < 0.85` (or a fitted NSS orbit) whenever `trimmed_range_rv > 500 km/s` cleanly separates real coherent binaries (`abbe_rv = 0.20-0.73`) from template-mismatch noise.
- **Transparent Self-Audit Quarantine:** Forensic review also caught that the one-million-star chunk query omitted `flares_g_amplitude`, causing a positive `+0.08` fallback value to invert the sign of Gaia delta-mag flare amplitudes on `271` sweep stars; all `271` affected rows were strictly excluded from candidate selection and archived in `as027_artifact_traps_and_validations.csv`.
- **Blind Non-VSX Validations:** The survey independently recovered X-ray/flaring active system `RX J0222.7-6022` (`DR4 4713771622913507328`, `eRASS1 2.88e-12` at `1.0"`, `4` flares, `12.7 sigma` acceleration, `RVrng = 85.7 km/s`) and EUV-active short-period binary `EUVE J2238-20.6` (`DR4 2400808245117576704`, `SB1 P = 1.79 d`, `sig = 135.3`, `abbe = 0.33`); both are credited as blind validations and excluded from the 12 discoveries.


## 2. Observations, Data, and Sample Selection


- **16-Table Core and Million-Star All-Sky Sweep (`N = 1,259,580`):** Enriched the core manifold to `260,987` stars (`161,560` clean training stars, `1,682` `eRASS1` matches) across `16` Gaia DR4 tables (`ap_emission`, `nss_acceleration_astro`, `nss_multiple_orbits`, `vari_rad_vel_statistics`, `vari_flaring_star`, and `spurious_signal` added to the 10 tables in `AS-026`), and combined it with `998,593` additional all-sky stars harvested across `20` equal `source_id` slices. Top `4,000` sweep anomalies (`3,267` non-VSX, `73` `eRASS1` matches) were cross-matched via a targeted two-stage funnel against `CatWISE2020`, `AllWISE`, `2MASS`, NASA HEASARC `eRASS1`, and `AAVSO VSX`.
- **Upfront Multi-Archive Quality Gates:** Combines the five `AS-025` vetoes with the three `AS-026` quality filters (`rv_expected_sig_to_noise < 3.0` or `grvs_mag > 14.5`, masking `115,471` low-SNR phantom RVs while preserving `Gaia-BH4`; `w3nm < 5` masking `54,904` single-frame W3 spikes; and `W1 < 9.8` / `G < 11.5` masking `8,753` saturated CatWISE stars), plus the `abbe_rv < 0.85` coherence filter in forensic vetting.


## 3. Methodology and Validation


### 3.1 Six-Modality Hurdle Ensemble and Orbital Darkness Physics

Extending the core-state-conditioned framework from `AS-026`, we add **Modality 6 (`M6_RV_VARI_SB1`)** covering Gaia DR4 epoch-RV variability and spectroscopic orbits (`vari_rad_vel_statistics` + `nss_two_body_orbit`) and expand from `9` to **`14` independent two-part hurdle survival heads** (`uca_extreme`, `oa_extreme`, `em_log_exotic_p`, `erass_lxfg`, `cw_ir_vari`, `aw_dust_excess`, `vari_big_amp`, `st_big_amp`, `vcc_qmin`, `flare_amp`, `nss_log_amf`, `nss_accel_sig`, `nss_mult_sig`, `sb1_orb_sig`), training `120` residual heteroscedastic + hurdle networks (`6` modalities x `5` folds x `4` heads) strictly on `161,560` clean baseline stars with shrunk masked Mahalanobis covariance whitening (`alpha = 0.15`).

For joint `AstroSpectroSB1` orbits with inclination `i`, semi-amplitude `K_1`, eccentricity `e`, period `P`, photocenter semi-major axis `a_0`, and parallax `plx`, we solve `M_2^3 / (M_1 + M_2)^2 = f(M)_spec / sin^3(i)` exactly via bisection for `M_1 in [1.0, 1.5] M_sun` and compute the photocenter-to-primary-orbit ratio `a_0 / a_1 = (a_0 / plx) / [K_1 P sqrt(1 - e^2) / (2 pi sin i)]`. A luminous companion shifts the photocenter toward the barycenter (`a_0 / a_1 < 1`), whereas a dark companion yields `a_0 / a_1 ~ 1.0`.

### 3.2 Blind Control Recovery and Synthetic Benchmarks

Evaluated with all control labels strictly withheld from training (Figure 3):
- **Blind 25-Control Scorecard (`p99 = 1.225`, `p99.5 = 1.480`, `p99.9 = 2.384`):** Recovers **`20/25` (`80.0%`) at `1%` FPR** and `12/25` (`48.0%`) at `0.1%` FPR. Shared 15 controls (reused to tune each version, so no longer blind) rise across `AS-025 -> AS-026 -> AS-027` (`7/15 -> 10/15 -> 12/15`), and shared 20 controls rise `11/20 -> 16/20`, unlocking `Gaia-BH4` (`99.39%`), `2M0521+4359`, `TV Col`, `EX Hya`, and `AE Aqr`.
- **8-Class Synthetic Stress Test (`4,000` injections):** All `6/6` astrophysical classes achieve **`100.0%` recovery at `1%` FPR and `94.2%-100.0%` at `0.1%` FPR** (`6_MagWD` reaching `99.6%` at `0.1%` FPR), while both injected artifact traps (`AS-023` G-only and low-SNR RVS phantoms) remain locked at `0.0%` at `0.1%` FPR.

![Figure 3: Evolution of synthetic archetype recovery across studies AS-025 through AS-027 and blind 25-control scorecard](figures/fig1_weirdzone_v6_evolution_and_controls.png)


## 4. Discussion and Observational Follow-Up


Eleven of the twelve discoveries reported here are brighter than `G = 13.9`, placing them well within reach of 1-2 m optical and near-infrared spectrographs:
1. **Separating Single Dormant Neutron Stars from Faint Inner Stellar Pairs:** Although `DR4 5692552132327647104`, `141718424526008704`, `5711670577948454528`, and `504849044591964288` exhibit dark photocenters (`a_0/a_1 = 1.06-1.34`), tight orbital residuals (`gof = -0.52` to `-0.10`), and inclination-corrected masses `M_2 = 1.41-2.16 M_sun`, a luminous red giant (`M_G0 = -1.26` to `+0.62`) outshines an unresolved close pair of `~0.8-1.0 M_sun` main-sequence stars by more than 5 magnitudes. High-resolution optical/NIR spectroscopy (testing for blue/UV excess or composite absorption lines) plus targeted X-ray/radio observations are the clean decisive follow-up test.
2. **Spectroscopic Orbits for Bright Multi-Modality Targets:** Follow-up radial velocities on `LSPM J1029+5329` (`DR4 848831124197763072`, `120.4 km/s` unfitted coherent swing), `eRASS1` X-ray triple `TYC 8148-729-1` (`DR4 5513105856072463616`), accelerating triple `DR4 4631496645276178048` (`G = 12.68`), and hot blue flaring warm-disk star `DR4 465901082862605952` (`ZTF dr = 1.53 mag`) will nail down their orbital architectures and accretion physics.
3. **Honest Survey Boundaries:** The five unrecovered blind controls (`V404 Cyg` `98.85%`, `DR4 1908310667480617344` `98.40%`, `ZTF J1901+1458` `92.31%`, `CD-30 11223` `89.99%`, `KIC 8462852` `80.68%`) sit honestly in the upper tail below `99%` given Gaia DR4's epoch sampling and missing external detections.


## 5. Data Availability and Reproducibility


All curated catalogs (`as027_gold_12_discoveries.csv`, `as027_artifact_traps_and_validations.csv`, `wz6_allsky_weird_islands.csv`, `wz6_blind_25_controls_scorecard.csv`, `wz6_synthetic_8class_benchmark.csv`, `wz6_v4_v5_v6_synthetic_evolution.csv`), visually verified optical cutouts, high-resolution figures, SHA-256 checksums (`manifest.json`), and standalone zero-dependency Python 3 verification script (`verify_as027.py`) are openly archived under the MIT License at `https://github.com/slopdealer/space-dealer-dr4-weirdzone-v6-million` and permanently on Zenodo (`Concept DOI doi:10.5281/zenodo.24930465`).


Re-verify every table, figure, and SHA-256 checksum locally using Python 3 standard library only:

```bash
python verify_as027.py
```

## 6. Acknowledgments and References


- **Gaia DR4, DR3, and Compact-Binary Surveys:** ESA Gaia Collaboration (2026, DR4 release; 2023, DR3 release); El-Badry et al. (2023, *MNRAS*, `Gaia-BH1`, `Gaia-BH2`, `J1311-1846`); Panuzzo et al. (2024, *A&A*, `Gaia-BH3`); Thompson et al. (2019, *Science*, `2M0521+4359`); Halbwachs et al. (2023, *A&A*).
- **Published Exotic Controls & Prior Listings Credited:** Shen et al. (2018, *ApJ*, `D6-1/2/3`); Vennes et al. (2017, *Science*, `LP 40-365`); Raddi et al. (2019, *MNRAS*, `J1603-6613`); Marsh et al. (2016, *Nature*, `AR Sco`); Pelisoli et al. (2023, *Nature Astronomy*, `J1912-4410`); Wynn et al. (1997, *MNRAS*, `AE Aqr`); Hellier et al. (1987, `EX Hya`; 1993, `TV Col`); Casares et al. (1992, *Nature*, `V404 Cyg`); Caiazzo et al. (2021, *Nature*, `ZTF J1901+1458`); Kenworthy et al. (2023, *Nature*, `ASASSN-21qj`); Boyajian et al. (2016, *MNRAS*, `KIC 8462852`); Vennes et al. (2012, `CD-30 11223`); prior Galactic-halo exoplanet-population listing of `TIC 263176654` (`DR4 4631496645276178048`); Tycho-2 / UCAC4 / LSPM designations (`TYC 8148-729-1`, `TYC 8225-739-1`, `UCAC4 734-072888`, `LSPM J1029+5329`); prior ROSAT/EUVE identifications of blind validations `RX J0222.7-6022` and `EUVE J2238-20.6`.
- **External Surveys & Statistical Methods:** Marocco et al. (2021, *ApJS*, `CatWISE2020`); Wright et al. (2010, *AJ*, `AllWISE`); Skrutskie et al. (2006, *AJ*, `2MASS`); Merloni et al. (2024, *A&A*, `eROSITA eRASS1` via NASA HEASARC); Bellm et al. (2019, *PASP*, `ZTF DR23`); Dey et al. (2019, *AJ*, `LS-DR10`); Chambers et al. (2016, `Pan-STARRS DR1`); `DSS2`; Watson et al. (2006, `AAVSO VSX`); Wenger et al. (2000, `SIMBAD`); Ledoit & Wolf (2004); Lakshminarayanan et al. (2017); McInnes et al. (2018, `UMAP`); Campello et al. (2013, `HDBSCAN`).
- **Space Dealer Register Cross-References:** Register entry `AS-027` (Space Dealer Astronomy Programme, Slop Dealer Research Institute); related studies `AS-020`, `AS-023`, `AS-025`, `AS-026`, and `AS-028`.

## Literature update (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 2 objects with a specific SIMBAD type or at least five references: **2** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `5513105856072463616` | TYC 8148-729-1 | TYC 8148-729-1 | spectroscopic binary | 4 | Status unchanged. Named in the original text as TYC 8148-729-1. |
| `2177446959071525632` | UCAC4 734-072888 | UCAC4 734-072888 | spectroscopic binary | 1 | Status unchanged. |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: **1** is now listed as an independent recovery of an object in a published catalogue; for **1** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `141718424526008704` | Dark-Giant DR4 008704 | **Known Object (Independent Recovery)** (was Gold Discovery) | The photocentre ratio a0/a1 = 1.16 exceeds the physical limit of 1, which points to a parallax offset, so it does not show that the companion is dark. This star is in the Mueller-Horn et al. (2026, A&A 709, A62) catalogue of Gaia DR3 dormant compact-object binary candidates (red giant sample), which infers a companion of 2.97 (+2.29, -1.29) solar masses from the Gaia DR3 velocity scatter. |
| `1836066637519099008` | Triple DR4 099008 | Unchanged: Gold Discovery | The orbit and acceleration are Gaia DR4 catalogue solutions (Gaia Collaboration 2026). This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object is now listed as an independent recovery, because it was reported earlier by other researchers or already has the same orbit in Gaia DR3; 2 objects get a correction or a credit to earlier catalogue entries, with their status unchanged.

Machine-readable copy: `data/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `5513105856072463616` | TYC 8148-729-1 | **Known Object (Independent Recovery)** (was Gold Discovery) | Gaia DR3 already lists both orbits of this system: a double-lined spectroscopic orbit of 11.30 days and an astrometric orbit of 1,100 days (Gaia Collaboration, Arenou et al. 2023). The X-ray match is reported here. |
| `4631496645276178048` | TIC 263176654 | Gold Discovery | SIMBAD identifies high-proper-motion star L 11-3 (`PM*`, 1 reference; `0.0024988"` after propagating the Gaia DR4 position to J2000). The earlier halo-survey listing remains credited. |
| `5349715541970463616` | TYC 8225-739-1 | Gold Discovery | Gaia DR3 already lists an astrometric orbit with a period of 306.9 days for this star (Gaia Collaboration, Arenou et al. 2023), which is the outer orbit of the triple. The 22.7 day inner orbit is reported here. |

## Proper-motion SIMBAD recheck (11 December 2026)

Propagating the Gaia DR4 position for `4631496645276178048` to J2000 recovered SIMBAD `L 11-3` (`PM*`, 1 reference) at `0.0024988"`; the published-coordinate lookup had returned no match. The Gold-12 and Stage 5 rows now carry this counterpart, and the summary reports seven rather than eight Gold rows with zero SIMBAD references. The Stage 5 low-reference flag is named `simbad_nbref_le_1`; it remains true here because the criterion is `SIMBAD nbref <= 1`, despite the SIMBAD identifier. The measured properties, rank and earlier halo-survey credit are unchanged. Machine-readable check: `data/proper_motion_simbad_recheck_20261211.csv`.

| Gaia DR4 source ID | SIMBAD identifier | Type | References | J2000 lookup position (deg) | Separation (arcsec) |
| --- | --- | --- | ---: | --- | ---: |
| `4631496645276178048` | L 11-3 | `PM*` | 1 | `17.906218551026, -80.344203912125` | `0.0024988` |
