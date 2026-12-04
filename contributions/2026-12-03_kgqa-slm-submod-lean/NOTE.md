# Coupled Activation Flow and Submodular Path Selection for Context-Bounded Knowledge Graph Question Answering: Constructive Lean 4 Universal context-budget monotonicity proving selecting fewer KG reasoning paths `k1 <= k2` of token length `L` within SLM context cap `k2 * L <= C` guarantees `k1 * L <= C`

- **Original Paper:** Yang Gao, Zuoxu Zhao, Jianshu Zhang, Xing Wang, Lin Meng, [arXiv:2612.03321](https://arxiv.org/abs/2612.03321)
- **Date (UTC):** 2026-12-04T04:51:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e88689c7cface1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kgqa_slm_submod.py`](src/verify_kgqa_slm_submod.py), [`lean/KgqaSlmSubmod.lean`](lean/KgqaSlmSubmod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yang Gao, Zuoxu Zhao, Jianshu Zhang, Xing Wang, Lin Meng ([arXiv:2612.03321](https://arxiv.org/abs/2612.03321), *Coupled Activation Flow and Submodular Path Selection for Context-Bounded Knowledge Graph Question Answering*) study Coupled Activation Flow and Submodular Path Selection for Context-Bounded Knowledge Graph Question Answering.

## Our Verified Contribution

1. **Universal context-budget monotonicity proving selecting fewer KG reasoning paths `k1 <= k2` of token length `L` within SLM context cap `k2 * L <= C` guarantees `k1 * L <= C` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Context-Bounded Local-SLM KGQA Submodular Path-Budget Feasibility Bound) (Python `0/0/0`, `8e88689c7cface1b`):** exact-Q/integer verification.
