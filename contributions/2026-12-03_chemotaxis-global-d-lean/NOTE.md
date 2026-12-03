# Global classical solutions for chemotaxis with signal consumption in bounded domains: Constructive Lean 4 Universal Discrete Neumann-Flux Cell-Mass Conservation, Zero-Axiom Small-Data Lifting & Dissipation Nonnegativity

- **Original Paper:** Fengqiang Shi, Wendong Wang, Guoxu Yang, [arXiv:2612.03707](https://arxiv.org/abs/2612.03707)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`08287e96c328f9d7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_chemotaxis_global_d.py`](src/verify_chemotaxis_global_d.py), [`lean/ChemotaxisGlobalD.lean`](lean/ChemotaxisGlobalD.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fengqiang Shi, Wendong Wang, Guoxu Yang ([arXiv:2612.03707](https://arxiv.org/abs/2612.03707), *Global classical solutions for chemotaxis with signal consumption in bounded domains*) prove global existence and uniqueness of classical solutions to Neumann chemotaxis-consumption for arbitrary dimension d >= 1 and large nonnegative initial data.

## Our Verified Contribution

1. **Universal Discrete Neumann-Flux Cell-Mass Conservation, Zero-Axiom Small-Data Lifting & Dissipation Nonnegativity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Neumann Mass Conservation & Signal Decay Audit (Python `0/0/0`, `08287e96c328f9d7`):** exact-Q/integer verification.
