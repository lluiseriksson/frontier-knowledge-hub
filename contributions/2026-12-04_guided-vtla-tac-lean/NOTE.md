# GuidedVTLA: Where Proactive Tactile Guidance Meets Reactive Tactile Refinement: Constructive Lean 4 Universal Two-Stage Tactile Error Contraction proving proactive guidance (`ePro < eInit`) followed by reactive refinement (`eRef < ePro`) strictly reduces pose error `eRef < eInit` with exact telescoping drop `(eInit - ePro) + (ePro - eRef) = eInit - eRef`

- **Original Paper:** Shengqi Xu, Guojin Zhong, Yutao Fan, Tianyi Lu, Yuhan Zhu, Yutao Ling, Zhiying Du, Shunlin Lu, Ziyi Ye, Zuxuan Wu, Yu-Gang Jiang, [arXiv:2612.05631](https://arxiv.org/abs/2612.05631)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ce171f94574771aa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_guided_vtla_tac.py`](src/verify_guided_vtla_tac.py), [`lean/GuidedVtlaTac.lean`](lean/GuidedVtlaTac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shengqi Xu, Guojin Zhong, Yutao Fan, Tianyi Lu, Yuhan Zhu, Yutao Ling, Zhiying Du, Shunlin Lu, Ziyi Ye, Zuxuan Wu, Yu-Gang Jiang ([arXiv:2612.05631](https://arxiv.org/abs/2612.05631), *GuidedVTLA: Where Proactive Tactile Guidance Meets Reactive Tactile Refinement*) study GuidedVTLA: Where Proactive Tactile Guidance Meets Reactive Tactile Refinement.

## Our Verified Contribution

1. **Universal Two-Stage Tactile Error Contraction proving proactive guidance (`ePro < eInit`) followed by reactive refinement (`eRef < ePro`) strictly reduces pose error `eRef < eInit` with exact telescoping drop `(eInit - ePro) + (ePro - eRef) = eInit - eRef` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GuidedVTLA Proactive-plus-Reactive Tactile Error Contraction) (Python `0/0/0`, `ce171f94574771aa`):** exact-Q/integer verification.
