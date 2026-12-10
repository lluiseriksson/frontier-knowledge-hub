# On two open problems concerning fractional zero forcing (`arXiv:2612.08785`)

- **Cycle:** `#3202` | **Contrib:** `#25457` | **Sweep:** `#28328`
- **Opportunity ID:** `OPP-2026-12-10-28233`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_fractional_zero_forcing.py`](./verify_fractional_zero_forcing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eea728863e41a11e4d1d4d8972cc134737e62f1de7353adf4639ca37fa55db23`
- **Lean 4.36.0 Module:** [`FractionalZeroForcing.lean`](./FractionalZeroForcing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strict separation ft(D) = M(D) = 3 < Z^*(D) = 10/3 < Z(D) = 4 thm:main, G_{r,s} family E:thm:intro-main, complete-graph primal-dual LP equality Z^*(K_n) = n/2 eq:primal/eq:dual, and fort lifting.

- Verified 3 exact-Q graph-forcing suites confirming D and G_{r,s} parameter separations and exact fort cover/packing LP match Z^*(K_n) = n/2 for n in 2..7
- Formalized 20 Init-only Lean 4.36.0 theorems including d_graph_strict_chain, grs_min_order, and hierarchy_ft_le_z (ALL_ZERO_BAD)
