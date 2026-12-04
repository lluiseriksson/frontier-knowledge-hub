# C2F-GCR: A "Coarse-to-Fine" Two-Stage Generative Method for Craniofacial Reconstruction: Constructive Lean 4 Universal coarse-to-fine residual closure proving adding fine texture refinement `f_tgt - f_c` to coarse cranial mesh `f_c` recovers `f_tgt` identically, with refinement vanishing IFF coarse stage already matches target (`f_c = f_tgt`)

- **Original Paper:** Longqian Ma, Wei Hu, Wenfeng Zhang, Yi Zhang, Pan Zeng, Wen Yang, [arXiv:2612.03283](https://arxiv.org/abs/2612.03283)
- **Date (UTC):** 2026-12-04T04:51:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4387d9478fcb15f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_c2fgcr_skull_fac.py`](src/verify_c2fgcr_skull_fac.py), [`lean/C2fgcrSkullFac.lean`](lean/C2fgcrSkullFac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Longqian Ma, Wei Hu, Wenfeng Zhang, Yi Zhang, Pan Zeng, Wen Yang ([arXiv:2612.03283](https://arxiv.org/abs/2612.03283), *C2F-GCR: A "Coarse-to-Fine" Two-Stage Generative Method for Craniofacial Reconstruction*) study C2F-GCR: A "Coarse-to-Fine" Two-Stage Generative Method for Craniofacial Reconstruction.

## Our Verified Contribution

1. **Universal coarse-to-fine residual closure proving adding fine texture refinement `f_tgt - f_c` to coarse cranial mesh `f_c` recovers `f_tgt` identically, with refinement vanishing IFF coarse stage already matches target (`f_c = f_tgt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (C2F-GCR Two-Stage Coarse-to-Fine Craniofacial Residual Closure Identity) (Python `0/0/0`, `f4387d9478fcb15f`):** exact-Q/integer verification.
