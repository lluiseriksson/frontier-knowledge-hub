# Frustration in system with intercalated and bilayer smectic structure: Constructive Lean 4 Universal Smectic Spacing Contraction proving intercalated smectic layer spacing `1 <= dInt` strictly smaller than full bilayer spacing `dBi` (`dInt < dBi`) contracts repeat period by `dBi - dInt` with `1 ≤ dBi - dInt`, `dBi - dInt < dBi`, and `(dBi - dInt) + dInt = dBi`.

- **Original Paper:** Calum J. Gibb, Claudio Flores Fernandez, Magdalena M. Majewska et al., [arXiv:2611.34072](https://arxiv.org/abs/2611.34072)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`215d21a5d4874d42`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_interc_smec_fr.py`](src/verify_interc_smec_fr.py), [`lean/IntercSmecFr.lean`](lean/IntercSmecFr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Calum J. Gibb, Claudio Flores Fernandez, Magdalena M. Majewska et al. ([arXiv:2611.34072](https://arxiv.org/abs/2611.34072), *Frustration in system with intercalated and bilayer smectic structure*) study Frustration in system with intercalated and bilayer smectic structure.

## Our Verified Contribution

1. **Universal Smectic Spacing Contraction proving intercalated smectic layer spacing `1 <= dInt` strictly smaller than full bilayer spacing `dBi` (`dInt < dBi`) contracts repeat period by `dBi - dInt` with `1 ≤ dBi - dInt`, `dBi - dInt < dBi`, and `(dBi - dInt) + dInt = dBi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frustrated Intercalated-vs-Bilayer Smectic Layer-Spacing Contraction Identity) (Python `0/0/0`, `215d21a5d4874d42`):** exact-Q/integer verification.
