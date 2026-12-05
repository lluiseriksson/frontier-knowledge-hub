# RAPID: How to distill models in-domain (fast): Constructive Lean 4 Universal In-Domain Distillation Inference Gain proving deploying a distilled student (`cStu < cTch`) across `N >= 1` in-domain queries strictly reduces inference compute `N * cStu < N * cTch` by exact `N * (cTch - cStu)`

- **Original Paper:** Felix B. Mueller, Jan F. Meier, Alexander Ecker, Timo Lüddecke, [arXiv:2612.06138](https://arxiv.org/abs/2612.06138)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8ae5b06d36a5ddce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rapid_indom_dis.py`](src/verify_rapid_indom_dis.py), [`lean/RapidIndomDis.lean`](lean/RapidIndomDis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Felix B. Mueller, Jan F. Meier, Alexander Ecker, Timo Lüddecke ([arXiv:2612.06138](https://arxiv.org/abs/2612.06138), *RAPID: How to distill models in-domain (fast)*) study RAPID: How to distill models in-domain (fast).

## Our Verified Contribution

1. **Universal In-Domain Distillation Inference Gain proving deploying a distilled student (`cStu < cTch`) across `N >= 1` in-domain queries strictly reduces inference compute `N * cStu < N * cTch` by exact `N * (cTch - cStu)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RAPID Fast In-Domain Distillation Student-vs-Teacher Inference Savings) (Python `0/0/0`, `8ae5b06d36a5ddce`):** exact-Q/integer verification.
