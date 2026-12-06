# Activation-Aware Balancing of Fused CPU and GPU Expert Execution for Offline MoE Inference: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Borui Xu, Weihao Cui, Yao Chen et al., [arXiv:2611.40668](https://arxiv.org/abs/2611.40668)
- **Date (UTC):** 2026-12-06T18:24:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f213adaed1229b70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_activation_aware_balancing_40668.py`](src/verify_activation_aware_balancing_40668.py), [`lean/ActivationAwareBalancing40668.lean`](lean/ActivationAwareBalancing40668.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Borui Xu, Weihao Cui, Yao Chen et al. ([arXiv:2611.40668](https://arxiv.org/abs/2611.40668), *Activation-Aware Balancing of Fused CPU and GPU Expert Execution for Offline MoE Inference*) present results in cs.DC.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `f213adaed1229b70`):** exact rational/integer verification.
