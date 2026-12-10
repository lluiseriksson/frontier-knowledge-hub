# Sweep #28328 — On two open problems concerning fractional zero forcing (`arXiv:2612.08785`, Cycle #3202)

- **Date:** 2026-12-10
- **Paper:** *On two open problems concerning fractional zero forcing*, `arXiv:2612.08785` (`Combinatorics (math.CO)`)
- **Contribution:** [#25457 — `contributions/2026-12-10_fractional_zero_forcing/NOTE.md`](../contributions/2026-12-10_fractional_zero_forcing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28233` | **Verifier SHA-256:** `eea728863e41a11e4d1d4d8972cc134737e62f1de7353adf4639ca37fa55db23`
- **Verification:** **CLEAN PASS** — `python -W error verify_fractional_zero_forcing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FractionalZeroForcing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q graph-forcing suites confirming D and G_{r,s} parameter separations and exact fort cover/packing LP match Z^*(K_n) = n/2 for n in 2..7
- Formalized 20 Init-only Lean 4.36.0 theorems including d_graph_strict_chain, grs_min_order, and hierarchy_ft_le_z (ALL_ZERO_BAD)
