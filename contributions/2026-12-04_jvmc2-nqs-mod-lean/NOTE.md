# jVMC 2.0: A modular and scalable library for neural quantum states: Constructive Lean 4 Universal Vectorized-MCMC Sample Count proving running `1 <= c` parallel Markov chains for `1 <= s` sweeps yields `c * s` variational samples satisfying `c ≤ c * s`, `s ≤ c * s`, and `1 ≤ c * s`.

- **Original Paper:** Massimo Solinas, Sven Benjamin Kožić, Wladislaw Krinitsin et al., [arXiv:2611.41541](https://arxiv.org/abs/2611.41541)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`665563df28586ab4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jvmc2_nqs_mod.py`](src/verify_jvmc2_nqs_mod.py), [`lean/Jvmc2NqsMod.lean`](lean/Jvmc2NqsMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Massimo Solinas, Sven Benjamin Kožić, Wladislaw Krinitsin et al. ([arXiv:2611.41541](https://arxiv.org/abs/2611.41541), *jVMC 2.0: A modular and scalable library for neural quantum states*) study jVMC 2.0: A modular and scalable library for neural quantum states.

## Our Verified Contribution

1. **Universal Vectorized-MCMC Sample Count proving running `1 <= c` parallel Markov chains for `1 <= s` sweeps yields `c * s` variational samples satisfying `c ≤ c * s`, `s ≤ c * s`, and `1 ≤ c * s`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (jVMC 2.0 Parallel MCMC-Chain Sample-Budget Scaling Identity) (Python `0/0/0`, `665563df28586ab4`):** exact-Q/integer verification.
