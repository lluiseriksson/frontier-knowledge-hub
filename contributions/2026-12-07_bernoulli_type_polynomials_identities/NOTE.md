# Cycle #1385 — Identities for a New Family of Bernoulli-Type Polynomials

- **Source:** [arXiv:2612.07182](https://arxiv.org/abs/2612.07182) (`math.CO` / `math.NT`)
- **Authors:** Kunle Adegoke, Robert Frontczak, Taras Goy
- **Scope:** Exact rational (`fractions.Fraction`) verification of the Bernoulli-type polynomials $Q_n(x)$ (`imhvkgk`), reflection law $Q_n(-x) = Q_n(x) + n x B_{n-1}$ (`kta4732`), binomial transform identities (`Qx_with_p`, `Qx_bin_tran`, `Qx_bin_tran2`), one-parameter relation (`Qx_one_param`, `Qx_param_1`), derivative identity (`Qx_derivative`), and shifted Bernoulli identities (`Ber_p`, `Ber_p_special`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_bernoulli_type_polynomials_identities.py`](verify_bernoulli_type_polynomials_identities.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`BernoulliTypePolynomialsIdentities.lean`](lean/BernoulliTypePolynomialsIdentities.lean)
