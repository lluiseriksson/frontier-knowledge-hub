# Chirality-tuned tricriticality in helical product states of quantum directors (`arXiv:2612.09984`)

- **Cycle:** `#2740` | **Contrib:** `#22760` | **Sweep:** `#25196`
- **Opportunity ID:** `OPP-2026-12-09-25101`
- **Domain:** `Condensed Matter, Quantum Directors & Helical Chiral States (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_cholesteric_director.py`](./verify_cholesteric_director.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=143c388af45a24824d9988250263c9d35eba3d3336b05b3ed577cb4e5ec5d7cd`
- **Lean 4.36.0 Module:** [`lean/CholestericDirectorHelical.lean`](./lean/CholestericDirectorHelical.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies traceless nematic Q-tensor contraction (n_i.n_j)^2 = Q_i:Q_j + 1/3, helical bond parameterization, and pure nematic energy e=-3.

- Verified 3 exact-Q suites covering 9 Q-tensor pairs over unit directors, rational Chebyshev helical bonds, and nematic phase energy (-3)
- Formalized 20 Init-only Lean 4.36.0 theorems including qDotCleared_eq_helicalTarget, traceQ2_vanishes, and helical_bond_pythagoras (ALL_ZERO_BAD)
