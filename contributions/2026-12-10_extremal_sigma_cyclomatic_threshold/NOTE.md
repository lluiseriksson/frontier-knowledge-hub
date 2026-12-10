# Extremal sigma-irregularity under cyclomatic constraints: threshold structure of the extremal graphs (`arXiv:2612.09846`)

- **Cycle:** `#2812` | **Contrib:** `#23202` | **Sweep:** `#25713`
- **Opportunity ID:** `OPP-2026-12-10-25618`
- **Domain:** `Extremal Graph Theory & Sigma-Irregularity, Threshold Structures (math.CO)`
- **Python Verifier (`-W error`):** [`verify_extremal_sigma_cycles.py`](./verify_extremal_sigma_cycles.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=08a59e5822ec78810cc3fb2feab5c96b06c91cf334a2198623e543965358b1ec`
- **Lean 4.36.0 Module:** [`lean/ExtremalSigmaIrreg.lean`](./lean/ExtremalSigmaIrreg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies M_1(H)=r(r+1)-2p(H) and Ali extremal sigma(F_{n,c}) across 18 graphs (F_{7,3}: M1=66, sigma=114), Kelmans shift gain=4, and 2D cell PDE differences.

- Verified 3 exact-Q suites covering 18 F_{n,c} graphs, Kelmans neighborhood-nesting shift M_1 gain = 2|X||Y| = 4, and exact 2D cell-difference PDE
- Formalized 20 Init-only Lean 4.36.0 theorems including sigmaAli_star, m1_disjoint_pairs, and kelmans_m1_gain (ALL_ZERO_BAD)
