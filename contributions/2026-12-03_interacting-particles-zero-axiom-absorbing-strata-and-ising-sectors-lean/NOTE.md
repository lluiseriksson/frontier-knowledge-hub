# Absorbing Empirical Strata for Interacting Particle Systems: Zero-Axiom Lean 4 Semigroup Dynamical Isolation, Non-Merging Tunnels & 2D Ising Three-Sector Partition

- **Original Paper:** Jean-Gabriel Attali, [arXiv:2612.02435](https://arxiv.org/abs/2612.02435)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12ae8eeb06351b99`), Lean 4.36.0 `4/4` (`3` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_absorbing_empirical_strata.py`](src/verify_absorbing_empirical_strata.py), [`lean/AbsorbingEmpiricalStrata.lean`](lean/AbsorbingEmpiricalStrata.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jean-Gabriel Attali ([arXiv:2612.02435](https://arxiv.org/abs/2612.02435), *Absorbing Empirical Strata for Interacting Particle Systems*) establishes a pathwise measure-semigroup transport principle showing that analytic/injective macroscopic cores and stationary strata are dynamically isolated, distinct empirical tunnels cannot merge in finite time, and 2D Glauber-Ising dynamics splits into three invariant sectors.

## Our Verified Contribution

1. **Zero-Axiom Measure-Semigroup Dynamical Isolation & Non-Merging Tunnels (Lean 4 `4/4`, **`3` axiom-free `[]`**, `0 Classical.choice`):** Proves with **ZERO AXIOMS `[]`**: (a) under finite-time injectivity, any stationary stratum `s` can neither be entered from outside (`Phi_t x = s -> x = s`) nor exited (`Phi_t s = s`); (b) non-merging empirical tunnels (`Phi_s x = Phi_{s+t} y -> x = Phi_t y`); and (c) forward-backward invariant analytic observable cores `{x | f x = y_0}` are dynamically isolated at all finite times; plus (d) exact 2D Glauber-Ising three-sector magnetization partition (`S > 0`, `S = 0`, `S < 0`) with spin-flip involution symmetry.
2. **Injective Semigroup & Ising Central-Binomial Entropy Audit (Python `0/0/0`):** Audits `240` semigroup transport/isolation checks over `Q^2` plus `19` Ising lattice sizes (`N = 2..20`) verifying exact spin-flip symmetry and the full-entropy lower bound `(2k+1)*C(2k, k) >= 2^{2k}`.
