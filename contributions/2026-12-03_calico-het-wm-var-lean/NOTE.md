# CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models: Constructive Lean 4 Universal variance-composition lower bound proving composing two uncertain mechanism world models (`1 <= v1`, `1 <= v2`) yields true uncertainty `v1 + v2 >= 2`, strictly dominating zero-variance point predictions and each single-model variance

- **Original Paper:** Hengjie Xie, Qiang Chen, Hui Liu, Yi Xu, Hao Guo, Xiu Su, [arXiv:2612.03945](https://arxiv.org/abs/2612.03945)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dce989195a9ca82`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_calico_het_wm_var.py`](src/verify_calico_het_wm_var.py), [`lean/CalicoHetWmVar.lean`](lean/CalicoHetWmVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hengjie Xie, Qiang Chen, Hui Liu, Yi Xu, Hao Guo, Xiu Su ([arXiv:2612.03945](https://arxiv.org/abs/2612.03945), *CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models*) study CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models.

## Our Verified Contribution

1. **Universal variance-composition lower bound proving composing two uncertain mechanism world models (`1 <= v1`, `1 <= v2`) yields true uncertainty `v1 + v2 >= 2`, strictly dominating zero-variance point predictions and each single-model variance (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CALICO Heterogeneous World-Model Point-Composition Overconfidence Gap) (Python `0/0/0`, `0dce989195a9ca82`):** exact-Q/integer verification.
