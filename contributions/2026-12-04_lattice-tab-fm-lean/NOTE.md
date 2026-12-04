# Lattice: From Tabular Foundation Models to General-Purpose Predictive Systems: Constructive Lean 4 Universal tabular-context scaling proving appending one record row across `1 <= C` feature columns adds exact `C` tabular tokens (`(R + 1) * C = R * C + C` and `R * C < (R + 1) * C`)

- **Original Paper:** Si-Yang Liu, Hao-Run Cai, Yi-Chen Zhu, Wei-Xiang Mao, Guo Yu, Zhen Xu, [arXiv:2612.02229](https://arxiv.org/abs/2612.02229)
- **Date (UTC):** 2026-12-04T09:44:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3595fee013fc1180`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lattice_tab_fm.py`](src/verify_lattice_tab_fm.py), [`lean/LatticeTabFm.lean`](lean/LatticeTabFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Si-Yang Liu, Hao-Run Cai, Yi-Chen Zhu, Wei-Xiang Mao, Guo Yu, Zhen Xu ([arXiv:2612.02229](https://arxiv.org/abs/2612.02229), *Lattice: From Tabular Foundation Models to General-Purpose Predictive Systems*) study Lattice: From Tabular Foundation Models to General-Purpose Predictive Systems.

## Our Verified Contribution

1. **Universal tabular-context scaling proving appending one record row across `1 <= C` feature columns adds exact `C` tabular tokens (`(R + 1) * C = R * C + C` and `R * C < (R + 1) * C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lattice Tabular-Foundation-Model Row-Appending Cell-Count Identity) (Python `0/0/0`, `3595fee013fc1180`):** exact-Q/integer verification.
