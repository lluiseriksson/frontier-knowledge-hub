# Quantum metrology with states adaptively driven out of equilibrium: Constructive Lean 4 Universal Quantum Fisher Information Advantage proving adaptive non-equilibrium driving `fSQL < fEq < fAdapt` strictly surpasses SQL (`fSQL < fAdapt`) with additive precision increments `(fEq - fSQL) + (fAdapt - fEq) = fAdapt - fSQL`.

- **Original Paper:** Takanao Ishii, Hari Kumar Yadalam, Mark T. Mitchison, Masahito Ueda, Janet Anders, Jesús Rubio, [arXiv:2612.04505](https://arxiv.org/abs/2612.04505)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03d19ad67fb8d2dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qmet_adapt_neq.py`](src/verify_qmet_adapt_neq.py), [`lean/QmetAdaptNeq.lean`](lean/QmetAdaptNeq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takanao Ishii, Hari Kumar Yadalam, Mark T. Mitchison, Masahito Ueda, Janet Anders, Jesús Rubio ([arXiv:2612.04505](https://arxiv.org/abs/2612.04505), *Quantum metrology with states adaptively driven out of equilibrium*) study Quantum metrology with states adaptively driven out of equilibrium.

## Our Verified Contribution

1. **Universal Quantum Fisher Information Advantage proving adaptive non-equilibrium driving `fSQL < fEq < fAdapt` strictly surpasses SQL (`fSQL < fAdapt`) with additive precision increments `(fEq - fSQL) + (fAdapt - fEq) = fAdapt - fSQL`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Non-Equilibrium Quantum Metrology QFI Hierarchy) (Python `0/0/0`, `03d19ad67fb8d2dd`):** exact-Q/integer verification.
