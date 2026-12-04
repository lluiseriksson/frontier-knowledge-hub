# PE-SHAP: Causally Interpretable Path-Wise Shapley Explanations: Constructive Lean 4 Universal Path-Wise Shapley Efficiency Identity proving additive path decomposition `baseVal + p1 + p2 = predVal` recovers exact attribution residual `p1 + p2 = predVal - baseVal`

- **Original Paper:** Maksym Buleshnyi, Joshua R. Loftus, Sakina Hansen, [arXiv:2612.00527](https://arxiv.org/abs/2612.00527)
- **Date (UTC):** 2026-12-04T12:06:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86dac7f0875550f7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_peshap_path_eff.py`](src/verify_peshap_path_eff.py), [`lean/PeshapPathEff.lean`](lean/PeshapPathEff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maksym Buleshnyi, Joshua R. Loftus, Sakina Hansen ([arXiv:2612.00527](https://arxiv.org/abs/2612.00527), *PE-SHAP: Causally Interpretable Path-Wise Shapley Explanations*) study PE-SHAP: Causally Interpretable Path-Wise Shapley Explanations.

## Our Verified Contribution

1. **Universal Path-Wise Shapley Efficiency Identity proving additive path decomposition `baseVal + p1 + p2 = predVal` recovers exact attribution residual `p1 + p2 = predVal - baseVal` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PE-SHAP Path-Wise Shapley Efficiency Identity) (Python `0/0/0`, `86dac7f0875550f7`):** exact-Q/integer verification.
