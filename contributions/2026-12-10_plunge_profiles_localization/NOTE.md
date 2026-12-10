# On Uniform Plunge Profiles for Time-Frequency Localization Operators (`arXiv:2612.09514`)

- **Cycle:** `#2927` | **Contrib:** `#23692` | **Sweep:** `#26273`
- **Opportunity ID:** `OPP-2026-12-10-26178`
- **Domain:** `Functional Analysis & Spectral Theory (math.FA; math.SP)`
- **Python Verifier (`-W error`):** [`verify_plunge_profiles.py`](./verify_plunge_profiles.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=432eed98e42a731e9c2c65d805e2464dc5d94b7073ea8087cbf7bc2402dd044a`
- **Lean 4.36.0 Module:** [`PlungeProfilesLocalization.lean`](./PlungeProfilesLocalization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ahlfors Cantor step series r_j = (j+1)^(-2) against telescoping majorants thm:intro-rate, Berezin-Lieb trace convexity sum psi(<A e_n, e_n>) <= tr(psi(A)) via Householder contractions, and HS overlap trace bounds prop:loc.

- Verified 3 exact-Q suites covering (j+1)^(-2) partial sums < 1 - 1/(M+1), 3x3 Householder PSD trace convexity, and disjoint domain additivity
- Formalized 20 Init-only Lean 4.36.0 theorems including ahlfors_cantor_strict_denom, berezin_lieb_2x2_diag_le_trace_sq, and quadratic_convex_subhomog (ALL_ZERO_BAD)
