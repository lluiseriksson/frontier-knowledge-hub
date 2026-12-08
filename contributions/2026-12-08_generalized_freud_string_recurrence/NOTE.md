# On the asymptotic expansion of the recurrence coefficients for generalized Freud weights (`arXiv:2612.11113`)

- **Cycle:** `#1930` | **Contrib:** `#18441` | **Sweep:** `#19937`
- **Opportunity ID:** `OPP-2026-12-08-19967`
- **Domain:** `Orthogonal Polynomials & Painleve Asymptotics (math.CA)`
- **Python Verifier (`-W error`):** [`verify_generalized_freud_string_recurrence.py`](./verify_generalized_freud_string_recurrence.py) — `CHECKS=462`, `OVERALL: ALL PASS`, `CERT_SHA256=afefcef172675ef223546327428e695096fd26db4731e953d250d38bf94d4180`
- **Lean 4.36.0 Module:** [`lean/GeneralizedFreudStringRecurrence.lean`](./lean/GeneralizedFreudStringRecurrence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives full asymptotic expansions via discrete Freud string equations beta_n(beta_{n-1}+beta_n+beta_{n+1}-t/2) = (n+(2*lam+1)*Delta_n)/4 and Painleve IV reductions.

- Verified exact-Q generalized Freud discrete string propagation, even-index lambda-independence, and Parity switch Delta_n in {0, 1}
- Formalized 20 Init-only Lean 4.36.0 theorems proving stringNum_pos_odd/even positivity for lam > -1 and exact parity reduction (ALL_ZERO_BAD)
