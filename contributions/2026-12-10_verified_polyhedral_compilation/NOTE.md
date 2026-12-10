# End-to-End Verified Polyhedral Compilation (`arXiv:2612.08368`)

- **Cycle:** `#3335` | **Contrib:** `#25920` | **Sweep:** `#28906`
- **Opportunity ID:** `OPP-2026-12-10-28811`
- **Domain:** `Programming Languages / Logic / Software Engineering (cs.PL; cs.LO; cs.SE)`
- **Python Verifier (`-W error`):** [`verify_verified_polyhedral_compilation.py`](./verify_verified_polyhedral_compilation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8153e4ac0609f9d62bd266b4035d2ceaac3a14c1efd684724bf4cba549fb0db2`
- **Lean 4.36.0 Module:** [`VerifiedPolyhedralCompilation.lean`](./VerifiedPolyhedralCompilation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact strip-mining tiling bijection B*q <= b < B*(q+1) across 15 points (thm:exact-realization), 2D band dependence preservation zero violations (eq:band-condition), and 4x4 untiled vs 2x2 tiled integer matmul equivalence (thm:end-to-end).

- Verified 3 exact-Z compiler-verification suites confirming tiling bijection decomposition, zero dependence-band violations, and tiled matmul equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including tile_remainder_lt, strip_mine_reconstruction, and refinement_transitive (ALL_ZERO_BAD)
