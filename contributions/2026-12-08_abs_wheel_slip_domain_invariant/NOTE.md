# Real-time optimization of wheel slip in anti-lock braking: extremum seeking with a unilateral sliding-mode slip loop (`arXiv:2612.11492`)

- **Cycle:** `#2117` | **Contrib:** `#18783` | **Sweep:** `#20569`
- **Opportunity ID:** `OPP-2026-12-08-20599`
- **Domain:** `Anti-Lock Braking Control & Domain Invariance (math.OC, eess.SY)`
- **Python Verifier (`-W error`):** [`verify_abs_wheel_slip_domain_invariant.py`](./verify_abs_wheel_slip_domain_invariant.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=adbfaa89345d270e46fa92950b4dcea6ba68ca55241032dfad65592207fd2073`
- **Lean 4.36.0 Module:** [`lean/AbsWheelSlipDomainInvariant.lean`](./lean/AbsWheelSlipDomainInvariant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies longitudinal wheel slip ratio lambda = (r_2 x_2 - r_1 x_1)/(r_2 x_2) in (0, 1) and positive normal force over domain D.

- Verified 6 exact-Q ABS state and sliding-mode disturbance checks confirming slip containment in (0, 1) and F_n positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including slipNum_lt_den, slip_complement_identity, and normalForceNum_pos (ALL_ZERO_BAD)
