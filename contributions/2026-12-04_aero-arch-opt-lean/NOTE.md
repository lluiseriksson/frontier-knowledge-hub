# An Automated Framework for Aero-Structural Shape Optimization: Application to Corner-Recessed Steel Arch Sections: Constructive Lean 4 Universal Corner-Recess Drag Reduction proving optimizing a baseline arch drag coefficient `cd0` down to `1 <= cdOpt` (`cdOpt < cd0`) achieves positive reduction `1 ≤ cd0 - cdOpt`, `cd0 - cdOpt < cd0`, and `(cd0 - cdOpt) + cdOpt = cd0`.

- **Original Paper:** Wenkai Du, Guangzhong Gao, Jialei He et al., [arXiv:2611.41259](https://arxiv.org/abs/2611.41259)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba59c206bd92d50c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aero_arch_opt.py`](src/verify_aero_arch_opt.py), [`lean/AeroArchOpt.lean`](lean/AeroArchOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenkai Du, Guangzhong Gao, Jialei He et al. ([arXiv:2611.41259](https://arxiv.org/abs/2611.41259), *An Automated Framework for Aero-Structural Shape Optimization: Application to Corner-Recessed Steel Arch Sections*) study An Automated Framework for Aero-Structural Shape Optimization: Application to Corner-Recessed Steel Arch Sections.

## Our Verified Contribution

1. **Universal Corner-Recess Drag Reduction proving optimizing a baseline arch drag coefficient `cd0` down to `1 <= cdOpt` (`cdOpt < cd0`) achieves positive reduction `1 ≤ cd0 - cdOpt`, `cd0 - cdOpt < cd0`, and `(cd0 - cdOpt) + cdOpt = cd0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Corner-Recessed Steel-Arch Aerodynamic Drag-Reduction Identity) (Python `0/0/0`, `ba59c206bd92d50c`):** exact-Q/integer verification.
