# Distributed Proportionate Flow-Shop Makespan: Constructive Lean 4 Universal 2-Job 2-Machine Order-Invariance C_max = p_1 + p_2 + max(p_1, p_2), Distributed Load Lower Bound & Zero-Axiom [] Multi-Factory Kernel

- **Original Paper:** Dvir Shabtay, Baruch Mor, Gur Mosheiov, [arXiv:2612.02642](https://arxiv.org/abs/2612.02642)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9457ed3b3f0ea4f6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_proportionate_flow_shop_makespan.py`](src/verify_proportionate_flow_shop_makespan.py), [`lean/ProportionateFlowShopMakespan.lean`](lean/ProportionateFlowShopMakespan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dvir Shabtay, Baruch Mor, and Gur Mosheiov ([arXiv:2612.02642](https://arxiv.org/abs/2612.02642), *Approximation Algorithms for Minimizing the Makespan in Distributed Proportionate Flow Shops*) develop approximation algorithms for minimizing makespan in distributed proportionate flow shops.

## Our Verified Contribution

1. **Universal 2-Job 2-Machine Proportionate Flow-Shop Schedule-Order Invariance `C_max(1,2) = C_max(2,1) = p_1 + p_2 + max(p_1, p_2)`, Universal Distributed Multi-Factory Load Lower Bound & Zero-Axiom `[]` 2-Factory Makespan Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why single-factory proportionate makespan depends only on `(sum p_j, max p_j)`.
2. **All-Permutation `S_4` Proportionate Flow-Shop Invariance & Distributed 2-Factory LPT vs Exact-OPT Audit (Python `0/0/0`):** certifies exact order invariance across all `24` permutations and tight load lower bounds.
