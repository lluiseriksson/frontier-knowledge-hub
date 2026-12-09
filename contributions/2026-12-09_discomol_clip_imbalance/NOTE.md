# DiscoMol: A Novel Meta-Learning Framework for Discovering Training Rules of Molecular Property Predictors (`arXiv:2612.10898`)

- **Cycle:** `#2365` | **Contrib:** `#20101` | **Sweep:** `#22152`
- **Opportunity ID:** `OPP-2026-12-09-22182`
- **Domain:** `Molecular Property Meta-Learning RL Clip & Reward Surrogates (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_discomol_clip_imbalance.py`](./verify_discomol_clip_imbalance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=91b9c90f82e40bd704b64fd25820059191f8a5b020d3d6c5cc490d9b61660a83`
- **Lean 4.36.0 Module:** [`lean/DiscoMolClipImbalance.lean`](./lean/DiscoMolClipImbalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DiscoMol clipped action enclosure [0, B-1] with idempotence, imbalance ratio rho >= 1, and bounded reward surrogate envelope [-1, 1].

- Verified 3 exact-Q action clip idempotence, class imbalance ratio, and rational Pade reward surrogate certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including clipUnit_idempotent, min2_le_max2, and rewMargin_le_pos (ALL_ZERO_BAD)
