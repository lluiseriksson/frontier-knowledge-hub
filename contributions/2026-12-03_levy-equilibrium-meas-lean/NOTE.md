# Equilibrium Measures & Renormalized Resolvents for Lévy Processes: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Resolvent Law-Characterization Equivalence, Equilibrium-Measure Factorization Uniqueness & Contrapositive Separation

- **Original Paper:** Mingdong Zhao, [arXiv:2612.03179](https://arxiv.org/abs/2612.03179)
- **Date (UTC):** 2026-12-03T15:43:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dedd3d1f5b680953`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_levy_equilibrium_meas.py`](src/verify_levy_equilibrium_meas.py), [`lean/LevyEquilibriumMeas.lean`](lean/LevyEquilibriumMeas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingdong Zhao ([arXiv:2612.03179](https://arxiv.org/abs/2612.03179), *On several properties of equilibrium measures for Lévy processes*) derives interior densities of equilibrium measures of compact sets and proves that the renormalized resolvent uniquely characterizes the law of the 1D Lévy process via the equilibrium measure.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Renormalized-Resolvent Law-Characterization Equivalence (`L1 = L2 ↔ renormRes L1 = renormRes L2`), Equilibrium-Measure Factorization Uniqueness & Contrapositive Separation (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** formalizes law determination from equilibrium measures with zero axioms.
2. **Exact-Q 4-Rate Compound-Poisson Resolvent Injectivity Audit (Python `0/0/0`):** checks `4/4` strictly decreasing distinct resolvents.
