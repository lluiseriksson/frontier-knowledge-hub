# Sweep #25758 — Fredholm composition and weighted composition operators on BMOA (`arXiv:2612.09682`, Cycle #2857)

- **Date:** 2026-12-10
- **Paper:** *Fredholm composition and weighted composition operators on BMOA*, `arXiv:2612.09682` (`Complex Analysis & Operator Theory, Fredholm Composition on BMOA (math.FA)`)
- **Contribution:** [#23247 — `contributions/2026-12-10_fredholm_composition_bmoa/NOTE.md`](../contributions/2026-12-10_fredholm_composition_bmoa/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25663` | **Verifier SHA-256:** `15d9bda0f01d919d4059e5b5578e6e0b4ed7e59185fee2ba5799015959baba34`
- **Verification:** **CLEAN PASS** — `python -W error verify_fredholm_bmoa.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FredholmCompositionBMOA.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Fredholm index multiplicity additivity (-6 on [2,1,3]), multiplier oscillation expansion, and Bloch bound |f'(0.6)| <= 125/32
- Formalized 20 Init-only Lean 4.36.0 theorems including multiplier_oscillation_identity, fredholm_invertible_iff_zero_zeros, and automorphism_schwarz_pick_balance (ALL_ZERO_BAD)
