# Sharp weighted endpoints for the spherical Szego projection and related singular integrals (`arXiv:2612.10673`)

- **Cycle:** `#2485` | **Contrib:** `#20990` | **Sweep:** `#23161`
- **Opportunity ID:** `OPP-2026-12-09-22687`
- **Domain:** `Harmonic Analysis & Weighted Spherical Szego Endpoints (math.FA)`
- **Python Verifier (`-W error`):** [`verify_szego_holder_conjugate_duality.py`](./verify_szego_holder_conjugate_duality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=22187dee92c50f807ba25440bd7814c121c2cec0ac7bd84f5efc34772fea5e3c`
- **Lean 4.36.0 Module:** [`lean/SzegoHolderConjugateDuality.lean`](./lean/SzegoHolderConjugateDuality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Holder conjugate duality 1/s + 1/s' = 1, Muckenhoupt A_2 Cauchy-Schwarz bound >= 1, and orthogonal projection defect complement.

- Verified 3 exact-Q Holder conjugate exponent, Muckenhoupt A_2 Jensen lower bound, and weak-L^1 distribution level checks
- Formalized 20 Init-only Lean 4.36.0 theorems including holder_shifted_prod, a2_cauchy_schwarz_two, and proj_complement_orthog (ALL_ZERO_BAD)
