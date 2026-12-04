# Inverse potential problems for coupled Cahn--Hilliard--Allen--Cahn phase field systems: Constructive Lean 4 Universal conservative Cahn-Hilliard exchange proving any signed diffusive flux `j` transferred between two phase-field control volumes `(c1, c2)` preserves exact total conserved phase mass (`(c1 - j) + (c2 + j) = c1 + c2`)

- **Original Paper:** Rurou Ma, Yuxuan Gong, Xiang Xu, [arXiv:2612.01094](https://arxiv.org/abs/2612.01094)
- **Date (UTC):** 2026-12-04T12:05:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6c9d47ab07cd346e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chac_phase_cons.py`](src/verify_chac_phase_cons.py), [`lean/ChacPhaseCons.lean`](lean/ChacPhaseCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rurou Ma, Yuxuan Gong, Xiang Xu ([arXiv:2612.01094](https://arxiv.org/abs/2612.01094), *Inverse potential problems for coupled Cahn--Hilliard--Allen--Cahn phase field systems*) study Inverse potential problems for coupled Cahn--Hilliard--Allen--Cahn phase field systems.

## Our Verified Contribution

1. **Universal conservative Cahn-Hilliard exchange proving any signed diffusive flux `j` transferred between two phase-field control volumes `(c1, c2)` preserves exact total conserved phase mass (`(c1 - j) + (c2 + j) = c1 + c2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coupled Cahn-Hilliard-Allen-Cahn Discrete Phase-Mass Conservation) (Python `0/0/0`, `6c9d47ab07cd346e`):** exact-Q/integer verification.
