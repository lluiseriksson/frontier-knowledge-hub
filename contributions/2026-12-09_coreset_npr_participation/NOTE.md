# Beyond Class Balance: Concept-Aware Coreset Selection for Object Detection (`arXiv:2612.10905`)

- **Cycle:** `#2361` | **Contrib:** `#20097` | **Sweep:** `#22148`
- **Opportunity ID:** `OPP-2026-12-09-22178`
- **Domain:** `Concept-Aware Object Detection Coresets & Spectral Participation Ratio (cs.CV, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_coreset_npr_participation.py`](./verify_coreset_npr_participation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2b11dbd072ac025e9ef188075bd0202f211aa161cd51bbc27045987f6f08125a`
- **Lean 4.36.0 Module:** [`lean/CoresetNprParticipation.lean`](./lean/CoresetNprParticipation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized participation ratio NPR_c = (sum lambda)^2 / (d_c * sum lambda^2) <= 1 via exact Cauchy-Schwarz and coreset budget slack.

- Verified 3 exact-Q NPR spectral upper bound <= 1, floor budget monotonicity, and unit-L2 feature normalization checks
- Formalized 20 Init-only Lean 4.36.0 theorems including npr2_id, nprNum2_le_den, and nprNum3_le_den (ALL_ZERO_BAD)
