# Joint Bayesian Network-informed Functional Inference for Highly Correlated Functional Variables: Constructive Lean 4 Universal Sparse-DAG Edge Savings proving an acyclic functional Bayesian network with `1 <= eDAG < maxE` edges strictly prunes `1 <= maxE - eDAG ∧ maxE - eDAG < maxE` absent conditional-dependence pairs with exact balance `eDAG + (maxE - eDAG) = maxE`.

- **Original Paper:** Mohamed Salem, Mengkun Chen, Inyoung Kim, Inuk Song, Tae-Ho Lee, [arXiv:2612.04676](https://arxiv.org/abs/2612.04676)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8831226d727b580`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bn_func_infer.py`](src/verify_bn_func_infer.py), [`lean/BnFuncInfer.lean`](lean/BnFuncInfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohamed Salem, Mengkun Chen, Inyoung Kim, Inuk Song, Tae-Ho Lee ([arXiv:2612.04676](https://arxiv.org/abs/2612.04676), *Joint Bayesian Network-informed Functional Inference for Highly Correlated Functional Variables*) study Joint Bayesian Network-informed Functional Inference for Highly Correlated Functional Variables.

## Our Verified Contribution

1. **Universal Sparse-DAG Edge Savings proving an acyclic functional Bayesian network with `1 <= eDAG < maxE` edges strictly prunes `1 <= maxE - eDAG ∧ maxE - eDAG < maxE` absent conditional-dependence pairs with exact balance `eDAG + (maxE - eDAG) = maxE`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian-Network Sparse DAG Edge-Budget Reduction Identity) (Python `0/0/0`, `e8831226d727b580`):** exact-Q/integer verification.
