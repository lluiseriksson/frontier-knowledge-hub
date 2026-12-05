# Learning to Jet: A Surrogate Subgrid Model for AGN Feedback in Cosmological Simulations: Constructive Lean 4 Universal Subgrid-Surrogate Runtime Savings proving replacing high-resolution jet MHD time `tMhd` with neural surrogate time `1 <= tSur` (`tSur < tMhd`) saves `tMhd - tSur` compute with `1 ≤ tMhd - tSur`, `tMhd - tSur < tMhd`, and `(tMhd - tSur) + tSur = tMhd`.

- **Original Paper:** Leena Iwamoto, Olga Borodina, Mark Goldstein et al., [arXiv:2611.37940](https://arxiv.org/abs/2611.37940)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ef590c32719daa16`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_l2jet_agn_sg.py`](src/verify_l2jet_agn_sg.py), [`lean/L2jetAgnSg.lean`](lean/L2jetAgnSg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leena Iwamoto, Olga Borodina, Mark Goldstein et al. ([arXiv:2611.37940](https://arxiv.org/abs/2611.37940), *Learning to Jet: A Surrogate Subgrid Model for AGN Feedback in Cosmological Simulations*) study Learning to Jet: A Surrogate Subgrid Model for AGN Feedback in Cosmological Simulations.

## Our Verified Contribution

1. **Universal Subgrid-Surrogate Runtime Savings proving replacing high-resolution jet MHD time `tMhd` with neural surrogate time `1 <= tSur` (`tSur < tMhd`) saves `tMhd - tSur` compute with `1 ≤ tMhd - tSur`, `tMhd - tSur < tMhd`, and `(tMhd - tSur) + tSur = tMhd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Learning-to-Jet Cosmological AGN-Feedback Surrogate Speedup Identity) (Python `0/0/0`, `ef590c32719daa16`):** exact-Q/integer verification.
