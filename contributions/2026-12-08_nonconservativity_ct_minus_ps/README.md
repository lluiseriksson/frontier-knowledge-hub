# Nonconservativity of CT^- Over PS (`arXiv:2612.11590`)

Pure-stdlib exact verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Lemma `lem:selector` and the proof-theoretic tautology hierarchy for `CT^-` over Peano Arithmetic with Satisfaction (`PS`, arXiv:2612.11590):

- Exact verification of Case 1/2/3 selector index schedules on `n = c!` blocks with disjointness on `0 <= r < m`.
- Strict containment `selectorIndexCase1 <= 2n`, period-matching identities `(n - j) + (r + 1)(i - j) = (n - i) + r d`, and factorial growth gaps.

## Files
- `verify_nonconservativity_ct_minus_ps.py` — pure-stdlib zero-float selector verifier.
- `lean/NonconservativityCtMinusPs.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
