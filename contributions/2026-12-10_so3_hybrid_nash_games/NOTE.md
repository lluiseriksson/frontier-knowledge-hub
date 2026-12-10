# Distributed Hybrid Feedback for Global Nash Equilibrium Seeking in Attitude Games on SO(3) (`arXiv:2612.15444`)

- **Cycle:** `#3400` | **Contrib:** `#26770` | **Sweep:** `#29861`
- **Opportunity ID:** `OPP-2026-12-10-29766`
- **Domain:** `Systems and Control (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_so3_hybrid_nash_games.py`](./verify_so3_hybrid_nash_games.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c79216adfa61e9f683d311c582bc5e9ea330c8e2d85dbc29310cceefd731156f`
- **Lean 4.36.0 Module:** [`So3HybridNashGames.lean`](./So3HybridNashGames.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational Cayley-Rodrigues SO(3) orthogonality & trace relation (tr(R)-1)/2 = cos(alpha) (eq:Ra, eq:dist), exact Frobenius-chordal norm equivalence ||R1-R2||_F^2 = 2*(3 - tr(R1^T R2)) = 4*(1 - cos alpha) (eq:normdist), and weighted potential synergy-gap reset descent.

- Verified 3 exact-Q SO(3) attitude-game suites confirming Rodrigues R^T R = I_3, det = 1, Frobenius-chordal metric equivalence, and 7/5 weighted potential synergy-gap jump
- Formalized 20 Init-only Lean 4.36.0 theorems including frob_chordal_equivalence, cayley_cos_sum_norm, and synergy_gap_strict_descent (ALL_ZERO_BAD)
