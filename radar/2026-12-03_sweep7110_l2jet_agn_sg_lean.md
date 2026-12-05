# Sweep #7110 — Learning to Jet: A Surrogate Subgrid Model for AGN Feedback in Cosmological Simulations: Constructive Lean 4 Universal Subgrid-Surrogate Runtime Savings proving replacing high-resolution jet MHD time `tMhd` with neural surrogate time `1 <= tSur` (`tSur < tMhd`) saves `tMhd - tSur` compute with `1 ≤ tMhd - tSur`, `tMhd - tSur < tMhd`, and `(tMhd - tSur) + tSur = tMhd`. (`arXiv:2611.37940`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Leena Iwamoto, Olga Borodina, Mark Goldstein et al. ([arXiv:2611.37940](https://arxiv.org/abs/2611.37940))
- **Contribution:** `contributions/2026-12-04_l2jet-agn-sg-lean` (#6848)
- **Verification:** Python `0/0/0` (`ef590c32719daa16`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Subgrid-Surrogate Runtime Savings proving replacing high-resolution jet MHD time `tMhd` with neural surrogate time `1 <= tSur` (`tSur < tMhd`) saves `tMhd - tSur` compute with `1 ≤ tMhd - tSur`, `tMhd - tSur < tMhd`, and `(tMhd - tSur) + tSur = tMhd`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Learning-to-Jet Cosmological AGN-Feedback Surrogate Speedup Identity) (`0/0/0`):** exact arithmetic audit (`ef590c32719daa16`).
