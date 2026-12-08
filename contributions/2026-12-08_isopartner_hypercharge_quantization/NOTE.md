# Dark matter as an isopartner of normal matter (`arXiv:2612.11475`)

- **Cycle:** `#2126` | **Contrib:** `#18792` | **Sweep:** `#20578`
- **Opportunity ID:** `OPP-2026-12-08-20608`
- **Domain:** `BSM Gauge Quantization & Dark Isopartners (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_isopartner_hypercharge_quantization.py`](./verify_isopartner_hypercharge_quantization.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=fa8677d74ec08e92ba38141995d7cf17d08e1303c1db21f04a336d727b9fe704`
- **Lean 4.36.0 Module:** [`lean/IsopartnerHyperchargeQuantization.lean`](./lean/IsopartnerHyperchargeQuantization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact generalized U(1) quantization Q = T3L + T3H + X, dark charge D = T3H + M, and Q - D gap conservation across SM/DM multiplets.

- Verified 6 exact-Q Standard Model and dark matter isopartner hypercharge multiplet assignments
- Formalized 20 Init-only Lean 4.36.0 theorems including qCharge_diff_dCharge, qCharge_doublet_step, and dCharge_neutral_iff (ALL_ZERO_BAD)
