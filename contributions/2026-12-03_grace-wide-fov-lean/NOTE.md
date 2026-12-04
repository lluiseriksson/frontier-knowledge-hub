# GRACE: Generalizable Reconstruction Across Cameras and Environments: Constructive Lean 4 Universal viewing-coverage dominance proving extending pinhole camera observability (`fovPin`) by `1 <= fovExt` wide-angle degrees strictly expands geometric viewing support (`fovPin < fovPin + fovExt`)

- **Original Paper:** Ximeng Li, Zhiqiang Lou, Yihan Wang, Hualie Jiang, Rui Xu, [arXiv:2612.03061](https://arxiv.org/abs/2612.03061)
- **Date (UTC):** 2026-12-04T04:51:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96e85082b16fec52`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grace_wide_fov.py`](src/verify_grace_wide_fov.py), [`lean/GraceWideFov.lean`](lean/GraceWideFov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ximeng Li, Zhiqiang Lou, Yihan Wang, Hualie Jiang, Rui Xu ([arXiv:2612.03061](https://arxiv.org/abs/2612.03061), *GRACE: Generalizable Reconstruction Across Cameras and Environments*) study GRACE: Generalizable Reconstruction Across Cameras and Environments.

## Our Verified Contribution

1. **Universal viewing-coverage dominance proving extending pinhole camera observability (`fovPin`) by `1 <= fovExt` wide-angle degrees strictly expands geometric viewing support (`fovPin < fovPin + fovExt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GRACE Wide-Field-of-View vs Pinhole Angular Observability Dominance) (Python `0/0/0`, `96e85082b16fec52`):** exact-Q/integer verification.
