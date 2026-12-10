# Sweep #25196 — Chirality-tuned tricriticality in helical product states of quantum directors (`arXiv:2612.09984`, Cycle #2740)

- **Date:** 2026-12-09
- **Paper:** *Chirality-tuned tricriticality in helical product states of quantum directors*, `arXiv:2612.09984` (`Condensed Matter, Quantum Directors & Helical Chiral States (cond-mat.str-el)`)
- **Contribution:** [#22760 — `contributions/2026-12-09_cholesteric_director_helical_states/NOTE.md`](../contributions/2026-12-09_cholesteric_director_helical_states/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25101` | **Verifier SHA-256:** `143c388af45a24824d9988250263c9d35eba3d3336b05b3ed577cb4e5ec5d7cd`
- **Verification:** **CLEAN PASS** — `python -W error verify_cholesteric_director.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CholestericDirectorHelical.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 9 Q-tensor pairs over unit directors, rational Chebyshev helical bonds, and nematic phase energy (-3)
- Formalized 20 Init-only Lean 4.36.0 theorems including qDotCleared_eq_helicalTarget, traceQ2_vanishes, and helical_bond_pythagoras (ALL_ZERO_BAD)
