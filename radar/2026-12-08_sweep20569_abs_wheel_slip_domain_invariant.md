# Sweep #20569 — Real-time optimization of wheel slip in anti-lock braking: extremum seeking with a unilateral sliding-mode slip loop (`arXiv:2612.11492`, Cycle #2117)

- **Date:** 2026-12-08
- **Paper:** *Real-time optimization of wheel slip in anti-lock braking: extremum seeking with a unilateral sliding-mode slip loop*, `arXiv:2612.11492` (`Anti-Lock Braking Control & Domain Invariance (math.OC, eess.SY)`)
- **Contribution:** [#18783 — `contributions/2026-12-08_abs_wheel_slip_domain_invariant/NOTE.md`](../contributions/2026-12-08_abs_wheel_slip_domain_invariant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20599` | **Verifier SHA-256:** `adbfaa89345d270e46fa92950b4dcea6ba68ca55241032dfad65592207fd2073`
- **Verification:** **CLEAN PASS** — `python -W error verify_abs_wheel_slip_domain_invariant.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AbsWheelSlipDomainInvariant.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q ABS state and sliding-mode disturbance checks confirming slip containment in (0, 1) and F_n positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including slipNum_lt_den, slip_complement_identity, and normalForceNum_pos (ALL_ZERO_BAD)
