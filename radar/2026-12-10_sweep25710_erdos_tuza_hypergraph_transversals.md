# Sweep #25710 — On a problem of Erdos and Tuza concerning hypergraph transversals (`arXiv:2612.09852`, Cycle #2809)

- **Date:** 2026-12-10
- **Paper:** *On a problem of Erdos and Tuza concerning hypergraph transversals*, `arXiv:2612.09852` (`Extremal Combinatorics & Hypergraph Transversals, Erdos-Tuza Conjecture (math.CO)`)
- **Contribution:** [#23199 — `contributions/2026-12-10_erdos_tuza_hypergraph_transversals/NOTE.md`](../contributions/2026-12-10_erdos_tuza_hypergraph_transversals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25615` | **Verifier SHA-256:** `3c63afaa99cee0be1a4a4516c81777079db48028efe01dc9e6719d70fcab70dd`
- **Verification:** **CLEAN PASS** — `python -W error verify_erdos_tuza_sigma.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ErdosTuzaTransversals.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Henning-Yeo + Stehlik sigma >= 0 synthesis, exhaustive bitmask tau=2 tau-critical sigma=0 witness, and 3/14 vs 1/4 gap (1/28)
- Formalized 20 Init-only Lean 4.36.0 theorems including fromestablished_sigma_nonneg, sigma_lower_4_slack, and hall_two_components (ALL_ZERO_BAD)
