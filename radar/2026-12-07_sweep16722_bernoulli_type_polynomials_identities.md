# Sweep #16722 — Identities for Bernoulli-Type Polynomials Q_n(x) (`arXiv:2612.07182`, Cycle #1385)

- **Date:** 2026-12-07
- **Paper:** *Identities for a new family of Bernoulli-type polynomials*, `arXiv:2612.07182` (`math.CO/math.NT`)
- **Contribution:** [#15645 — `contributions/2026-12-07_bernoulli_type_polynomials_identities/NOTE.md`](../contributions/2026-12-07_bernoulli_type_polynomials_identities/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16752` | **Lemma ID:** `LEM-2026-12-07-333316744`
- **Verification:** **CLEAN PASS** — 566/566 exact rational Q_n(x) reflection, binomial transform, derivative & Bernoulli checks pass (SHA-256 `994208db8ebfc8b0fbb466ae23ab4d69b0ca58e720a7ac1b212010f74f70539a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact rational Bernoulli numbers B_0..B_12 and Q_n(x) expansion eq:imhvkgk along with the reflection law Q_n(-x) = Q_n(x) + n x B_{n-1} (eq:kta4732).
- Exhaustively checked parametric binomial transforms eq:Qx_with_p, eq:Qx_bin_tran, eq:Qx_bin_tran2, derivative identity eq:Qx_derivative, and one-parameter eq:Qx_one_param.
- Verified shifted Bernoulli identities eq:Ber_p and eq:Ber_p_special up to degree 12, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
