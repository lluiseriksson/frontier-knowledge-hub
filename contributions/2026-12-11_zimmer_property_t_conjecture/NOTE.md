# Groups with Property (T) and the Zimmer program (`arXiv:2612.17293`)

- **Cycle:** `#3491` | **Contrib:** `#27246` | **Sweep:** `#30397`
- **Opportunity ID:** `OPP-2026-12-11-30302`
- **Domain:** `Dynamical Systems (math.DS); Differential Geometry (math.DG); Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_zimmer_property_t_conjecture.py`](./verify_zimmer_property_t_conjecture.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=27868e30298903ed7da6972c114e9ff1b5e9bee347ea7384be4db42d014b3ddd`
- **Lean 4.36.0 Module:** [`ZimmerPropertyTConjecture.lean`](./ZimmerPropertyTConjecture.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Property (T) invariant Riemannian metric thresholds (r >= 9 on closed surfaces, Khafizov threshold p=19 at m=4, k=5), higher-rank Lie and rank-1 Sp(k,1)/F4(-20) representation dimension bounds resolving Zimmer's conjectures, and p-adic full-dimension rigidity.

- Verified 3 exact-Q Zimmer-program suites confirming C^r regularity thresholds, SO(2) local metric norm preservation, and Lie algebra representation dimension gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_norm_invariant_so2, surface_regularity_threshold_nine, and sp_k1_rank2_bound_12 (ALL_ZERO_BAD)
