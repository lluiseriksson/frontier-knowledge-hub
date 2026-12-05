# Local and global susceptibility equality out of equilibrium for entropic and kinetic perturbations: Constructive Lean 4 Universal Entropic-Kinetic Response Split proving nonequilibrium linear susceptibility `cTot` partitioned into entropic fluctuation-dissipation part `cEnt` and frenetic/kinetic part `1 <= cKin` (`cEnt + cKin = cTot`) satisfies `cEnt < cTot` and `cTot - cEnt = cKin`.

- **Original Paper:** Takaaki Monnai, [arXiv:2611.37228](https://arxiv.org/abs/2611.37228)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c763498f30bda659`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neq_susc_eq.py`](src/verify_neq_susc_eq.py), [`lean/NeqSuscEq.lean`](lean/NeqSuscEq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takaaki Monnai ([arXiv:2611.37228](https://arxiv.org/abs/2611.37228), *Local and global susceptibility equality out of equilibrium for entropic and kinetic perturbations*) study Local and global susceptibility equality out of equilibrium for entropic and kinetic perturbations.

## Our Verified Contribution

1. **Universal Entropic-Kinetic Response Split proving nonequilibrium linear susceptibility `cTot` partitioned into entropic fluctuation-dissipation part `cEnt` and frenetic/kinetic part `1 <= cKin` (`cEnt + cKin = cTot`) satisfies `cEnt < cTot` and `cTot - cEnt = cKin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nonequilibrium Response Entropic-vs-Kinetic Susceptibility Decomposition) (Python `0/0/0`, `c763498f30bda659`):** exact-Q/integer verification.
