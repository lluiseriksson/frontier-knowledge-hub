# PunctumOmni: An Evidence-Centric Audiovisual Question Answering Dataset for Temporally Grounded Omni-MLLMs: Constructive Lean 4 Universal Temporal-Grounding Partition Conservation proving an audiovisual evidence interval `[tS, tE] ⊆ [0, T]` splits full clip duration into pre-evidence, evidence, and post-evidence segments `tS + (tE - tS) + (T - tE) = T` with `tE - tS <= T`

- **Original Paper:** Abduljalil Radman, Iram Fatima Aulakh, Ines Riahi, Zixin Guo, Jorma Laaksonen, [arXiv:2612.05855](https://arxiv.org/abs/2612.05855)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0698b29d1e8d516e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_punctum_omni_av.py`](src/verify_punctum_omni_av.py), [`lean/PunctumOmniAv.lean`](lean/PunctumOmniAv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abduljalil Radman, Iram Fatima Aulakh, Ines Riahi, Zixin Guo, Jorma Laaksonen ([arXiv:2612.05855](https://arxiv.org/abs/2612.05855), *PunctumOmni: An Evidence-Centric Audiovisual Question Answering Dataset for Temporally Grounded Omni-MLLMs*) study PunctumOmni: An Evidence-Centric Audiovisual Question Answering Dataset for Temporally Grounded Omni-MLLMs.

## Our Verified Contribution

1. **Universal Temporal-Grounding Partition Conservation proving an audiovisual evidence interval `[tS, tE] ⊆ [0, T]` splits full clip duration into pre-evidence, evidence, and post-evidence segments `tS + (tE - tS) + (T - tE) = T` with `tE - tS <= T` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PunctumOmni Temporally Grounded Audiovisual Evidence-Span Partition) (Python `0/0/0`, `0698b29d1e8d516e`):** exact-Q/integer verification.
