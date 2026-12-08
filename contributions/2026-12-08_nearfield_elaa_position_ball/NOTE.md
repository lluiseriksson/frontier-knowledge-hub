# Sensing-Assisted Adaptive Null Steering for Near-Field Physical Layer Security with Distributed ELAAs (`arXiv:2612.11473`)

- **Cycle:** `#2156` | **Contrib:** `#18822` | **Sweep:** `#20608`
- **Opportunity ID:** `OPP-2026-12-08-20638`
- **Domain:** `Near-Field Physical Layer Security & Distributed Arrays (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_nearfield_elaa_position_ball.py`](./verify_nearfield_elaa_position_ball.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=722fb3b91ba8453ccf54980e09a0c77cbb7587ef260c161c03e51dec9237a9c9`
- **Lean 4.36.0 Module:** [`lean/NearfieldElaaPositionBall.lean`](./lean/NearfieldElaaPositionBall.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies distributed ELAA sub-array count conservation and quadratic eavesdropper position uncertainty ball dx^2 + dy^2 <= rho^2.

- Verified 4 exact-Q ELAA array partitioning invariants and quadratic position-error slack guarantees
- Formalized 20 Init-only Lean 4.36.0 theorems including ballSlack_nonneg, arrayTotal_2_4_match, and sqErr2_mono_nonneg (ALL_ZERO_BAD)
