# Directional Anchored Knowledge Distillation: Decoupling Input Difficulty from Target Reliability: Constructive Lean 4 Universal teacher-anchor stability bound proving anchoring supervision to a cleaner teacher view (`ec <= ep`) over `N` hard training samples reduces cumulative teacher-target noise by exact `N * (ep - ec)`

- **Original Paper:** Yazeed Alharbi, Asma Ibrahim, Daulet Toibazar, Fahad Alotaibi, Haneen Alhomoud, Pedro Mengibar, [arXiv:2612.03713](https://arxiv.org/abs/2612.03713)
- **Date (UTC):** 2026-12-04T04:50:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06665aae9414571d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dakd_clean_anchor.py`](src/verify_dakd_clean_anchor.py), [`lean/DakdCleanAnchor.lean`](lean/DakdCleanAnchor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yazeed Alharbi, Asma Ibrahim, Daulet Toibazar, Fahad Alotaibi, Haneen Alhomoud, Pedro Mengibar ([arXiv:2612.03713](https://arxiv.org/abs/2612.03713), *Directional Anchored Knowledge Distillation: Decoupling Input Difficulty from Target Reliability*) study Directional Anchored Knowledge Distillation: Decoupling Input Difficulty from Target Reliability.

## Our Verified Contribution

1. **Universal teacher-anchor stability bound proving anchoring supervision to a cleaner teacher view (`ec <= ep`) over `N` hard training samples reduces cumulative teacher-target noise by exact `N * (ep - ec)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Directional Anchored Knowledge Distillation Clean-Target Instability Reduction) (Python `0/0/0`, `06665aae9414571d`):** exact-Q/integer verification.
