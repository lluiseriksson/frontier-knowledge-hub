# Sweep #19937 — On the asymptotic expansion of the recurrence coefficients for generalized Freud weights (`arXiv:2612.11113`, Cycle #1930)

- **Date:** 2026-12-08
- **Paper:** *On the asymptotic expansion of the recurrence coefficients for generalized Freud weights*, `arXiv:2612.11113` (`Orthogonal Polynomials & Painleve Asymptotics (math.CA)`)
- **Contribution:** [#18441 — `contributions/2026-12-08_generalized_freud_string_recurrence/NOTE.md`](../contributions/2026-12-08_generalized_freud_string_recurrence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19967` | **Verifier SHA-256:** `afefcef172675ef223546327428e695096fd26db4731e953d250d38bf94d4180`
- **Verification:** **CLEAN PASS** — `python -W error verify_generalized_freud_string_recurrence.py` -> `CHECKS=462`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GeneralizedFreudStringRecurrence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact-Q generalized Freud discrete string propagation, even-index lambda-independence, and Parity switch Delta_n in {0, 1}
- Formalized 20 Init-only Lean 4.36.0 theorems proving stringNum_pos_odd/even positivity for lam > -1 and exact parity reduction (ALL_ZERO_BAD)
