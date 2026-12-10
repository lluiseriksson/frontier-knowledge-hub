# Cyclically compact and cyclically nuclear disjointness preserving operators on Banach C(K)-modules (`arXiv:2612.10027`)

- **Cycle:** `#2725` | **Contrib:** `#22745` | **Sweep:** `#25181`
- **Opportunity ID:** `OPP-2026-12-09-25086`
- **Domain:** `Functional Analysis, Disjointness Preserving & Nuclear Operators (math.FA)`
- **Python Verifier (`-W error`):** [`verify_disjointness_nuclear.py`](./verify_disjointness_nuclear.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=40f7f5610523a11c36704c894dd7c2a8952ee4e83cc50062b07b87d2c108f597`
- **Lean 4.36.0 Module:** [`lean/DisjointnessNuclearBanachModules.lean`](./lean/DisjointnessNuclearBanachModules.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies disjoint lattice norm inequalities ||x|| <= ||x +- y||, cyclic nuclear bound nu(T) <= p*sum||T_n||, and Z_2 scaling.

- Verified 3 exact-Q suites covering 3 disjoint norm equalities, cyclic MNC upper bound 9/5, and Z_2 gliding-hump direct sum norms
- Formalized 20 Init-only Lean 4.36.0 theorems including disjoint_norm_le_plus, disjoint_norm_le_minus, and nuclearBound_cyclic_ge_one (ALL_ZERO_BAD)
