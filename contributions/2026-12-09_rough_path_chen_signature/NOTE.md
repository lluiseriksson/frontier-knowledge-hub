# Averaging principle for slow-fast systems of rough stochastic differential equations (`arXiv:2612.11088`)

- **Cycle:** `#2292` | **Contrib:** `#19638` | **Sweep:** `#21634`
- **Opportunity ID:** `OPP-2026-12-09-21664`
- **Domain:** `Rough Stochastic Differential Equations & Signatures (math.PR)`
- **Python Verifier (`-W error`):** [`verify_rough_path_chen_signature.py`](./verify_rough_path_chen_signature.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90008ee691ead6fd64a6aa99c38d41877ce925e8920e15209de9f1c02368cee6`
- **Lean 4.36.0 Module:** [`lean/RoughPathChenSignature.lean`](./lean/RoughPathChenSignature.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact level-2 Chen signature concatenation sig2(a,c) = sig2(a,b) + sig2(b,c) + 2*inc(a,b)*inc(b,c), Levy area antisymmetry, and Holder envelope.

- Verified 3 exact-Q 2D rough-path signature concatenations and antisymmetric Levy area computations
- Formalized 20 Init-only Lean 4.36.0 theorems including chen_identity_1d, chen_holder_bound, and levyArea2_neg_z (ALL_ZERO_BAD)
