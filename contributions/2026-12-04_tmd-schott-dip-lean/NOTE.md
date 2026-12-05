# Revisiting the Schottky-Mott Relation for Metal/ Transition Metal Dichalcogenide Interfaces: The Role of Interface Dipoles: Constructive Lean 4 Universal Dipole Barrier Shift proving interface dipole lowering `1 <= dDip` reduces ideal Schottky-Mott barrier `pSm` to effective contact barrier `pEff` (`pEff + dDip = pSm`), satisfying `pEff < pSm` and `pSm - pEff = dDip`.

- **Original Paper:** Chih-Piao Chuu, Shu-Jui Chang, Yu-Miin Sheu et al., [arXiv:2611.33929](https://arxiv.org/abs/2611.33929)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b468524e1a787d24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tmd_schott_dip.py`](src/verify_tmd_schott_dip.py), [`lean/TmdSchottDip.lean`](lean/TmdSchottDip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chih-Piao Chuu, Shu-Jui Chang, Yu-Miin Sheu et al. ([arXiv:2611.33929](https://arxiv.org/abs/2611.33929), *Revisiting the Schottky-Mott Relation for Metal/ Transition Metal Dichalcogenide Interfaces: The Role of Interface Dipoles*) study Revisiting the Schottky-Mott Relation for Metal/ Transition Metal Dichalcogenide Interfaces: The Role of Interface Dipoles.

## Our Verified Contribution

1. **Universal Dipole Barrier Shift proving interface dipole lowering `1 <= dDip` reduces ideal Schottky-Mott barrier `pSm` to effective contact barrier `pEff` (`pEff + dDip = pSm`), satisfying `pEff < pSm` and `pSm - pEff = dDip`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Metal/TMD Contact Interface-Dipole Schottky-Barrier-Height Renormalization) (Python `0/0/0`, `b468524e1a787d24`):** exact-Q/integer verification.
