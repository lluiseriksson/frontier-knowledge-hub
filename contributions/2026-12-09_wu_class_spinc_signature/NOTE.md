# Wu classes, signatures and Dirac indices on spin^c manifolds (`arXiv:2612.10374`)

- **Cycle:** `#2600` | **Contrib:** `#21490` | **Sweep:** `#23721`
- **Opportunity ID:** `OPP-2026-12-09-23626`
- **Domain:** `Algebraic Topology & Differential Geometry (math.AT, math.DG)`
- **Python Verifier (`-W error`):** [`verify_wu_class_spinc_signature.py`](./verify_wu_class_spinc_signature.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b0573dcb9178af681a73fe44e69f325bed565ddd48ce59a7ab951b673487a3a6`
- **Lean 4.36.0 Module:** [`lean/WuClassSpincSignature.lean`](./lean/WuClassSpincSignature.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Wu-modified signature invariant sigma_mu(M) = sigma(M) - <mu^2, [M]> == 0 (mod 8), bordism additivity, and Dirac index integrality.

- Verified 3 exact-integer mod-8 congruence, disjoint-union bordism additivity, and Wu mod-2 characteristic square lift checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_mu_additive, sigma_mu_div8_witness, and chern_shift_square_even (ALL_ZERO_BAD)
