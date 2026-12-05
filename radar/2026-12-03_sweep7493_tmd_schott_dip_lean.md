# Sweep #7493 — Revisiting the Schottky-Mott Relation for Metal/ Transition Metal Dichalcogenide Interfaces: The Role of Interface Dipoles: Constructive Lean 4 Universal Dipole Barrier Shift proving interface dipole lowering `1 <= dDip` reduces ideal Schottky-Mott barrier `pSm` to effective contact barrier `pEff` (`pEff + dDip = pSm`), satisfying `pEff < pSm` and `pSm - pEff = dDip`. (`arXiv:2611.33929`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Chih-Piao Chuu, Shu-Jui Chang, Yu-Miin Sheu et al. ([arXiv:2611.33929](https://arxiv.org/abs/2611.33929))
- **Contribution:** `contributions/2026-12-04_tmd-schott-dip-lean` (#7225)
- **Verification:** Python `0/0/0` (`b468524e1a787d24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Dipole Barrier Shift proving interface dipole lowering `1 <= dDip` reduces ideal Schottky-Mott barrier `pSm` to effective contact barrier `pEff` (`pEff + dDip = pSm`), satisfying `pEff < pSm` and `pSm - pEff = dDip`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Metal/TMD Contact Interface-Dipole Schottky-Barrier-Height Renormalization) (`0/0/0`):** exact arithmetic audit (`b468524e1a787d24`).
