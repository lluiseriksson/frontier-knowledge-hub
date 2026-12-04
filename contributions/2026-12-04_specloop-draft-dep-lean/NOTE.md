# Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers: Constructive Lean 4 Universal loop-draft efficiency proving drafting `1 <= K` tokens with strictly shallower recurrent loop depth (`dDraft < dFull`) strictly reduces total looped transformer passes (`K * dDraft < K * dFull`)

- **Original Paper:** Peihao Yang, Bo Gao, Teng Ma, Tinghe Zhu, Zheng Liu, Tao Ma, [arXiv:2612.00989](https://arxiv.org/abs/2612.00989)
- **Date (UTC):** 2026-12-04T12:05:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40336422e1284396`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_specloop_draft_dep.py`](src/verify_specloop_draft_dep.py), [`lean/SpecloopDraftDep.lean`](lean/SpecloopDraftDep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peihao Yang, Bo Gao, Teng Ma, Tinghe Zhu, Zheng Liu, Tao Ma ([arXiv:2612.00989](https://arxiv.org/abs/2612.00989), *Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers*) study Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers.

## Our Verified Contribution

1. **Universal loop-draft efficiency proving drafting `1 <= K` tokens with strictly shallower recurrent loop depth (`dDraft < dFull`) strictly reduces total looped transformer passes (`K * dDraft < K * dFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Speculative Loop-Transformer Shallow-Draft Depth Dominance) (Python `0/0/0`, `40336422e1284396`):** exact-Q/integer verification.
