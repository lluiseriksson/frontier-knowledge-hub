# Testing the viability of Rotating Teo Wormholes as a Source of Astrophysical Flares under-various Multi-Source Observations (`arXiv:2612.10916`)

- **Cycle:** `#2359` | **Contrib:** `#20095` | **Sweep:** `#22146`
- **Opportunity ID:** `OPP-2026-12-09-22176`
- **Domain:** `Rotating Teo Wormhole Spacetime Geometry & Flare-Out Conditions (gr-qc, astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_teo_wormhole_flareout_metric.py`](./verify_teo_wormhole_flareout_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bd0b6c4985afd0c049b999d1bfee5cfd89530dfeaab42edc8ab533a05077e658`
- **Lean 4.36.0 Module:** [`lean/TeoWormholeFlareoutMetric.lean`](./lean/TeoWormholeFlareoutMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Papapetrou (t,phi) submatrix determinant identity det G = -N^2 * g_{phi phi} <= 0 and wormhole throat flare-out criterion b*(1 - b_r) > 0.

- Verified 3 exact-Q Papapetrou metric determinant, throat flare-out b_r < 1, and ergoregion crossing certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including teo_metric_det_id, metricDet_lorentz_nonpos, and flareNum_throat_pos (ALL_ZERO_BAD)
