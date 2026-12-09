# Sweep #22146 — Testing the viability of Rotating Teo Wormholes as a Source of Astrophysical Flares under-various Multi-Source Observations (`arXiv:2612.10916`, Cycle #2359)

- **Date:** 2026-12-09
- **Paper:** *Testing the viability of Rotating Teo Wormholes as a Source of Astrophysical Flares under-various Multi-Source Observations*, `arXiv:2612.10916` (`Rotating Teo Wormhole Spacetime Geometry & Flare-Out Conditions (gr-qc, astro-ph.HE)`)
- **Contribution:** [#20095 — `contributions/2026-12-09_teo_wormhole_flareout_metric/NOTE.md`](../contributions/2026-12-09_teo_wormhole_flareout_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22176` | **Verifier SHA-256:** `bd0b6c4985afd0c049b999d1bfee5cfd89530dfeaab42edc8ab533a05077e658`
- **Verification:** **CLEAN PASS** — `python -W error verify_teo_wormhole_flareout_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TeoWormholeFlareoutMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Papapetrou metric determinant, throat flare-out b_r < 1, and ergoregion crossing certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including teo_metric_det_id, metricDet_lorentz_nonpos, and flareNum_throat_pos (ALL_ZERO_BAD)
