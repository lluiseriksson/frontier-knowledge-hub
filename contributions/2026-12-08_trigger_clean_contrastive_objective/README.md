# Cycle #2062 — Obfuscation Prompt Injection Regularized KL & Contrastive Margin Loss (`arXiv:2612.11588`)

- **Paper:** Andrei Baroian, Jie Zhang, Avital Shafran, Florian Tramèr, *Obfuscation as the Next Stage of Prompt Injections*, [`arXiv:2612.11588`](https://arxiv.org/abs/2612.11588) (`cs.CR`, `cs.AI`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_trigger_clean_contrastive_objective.py`](./verify_trigger_clean_contrastive_objective.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/TriggerCleanContrastiveObjective.lean`](./lean/TriggerCleanContrastiveObjective.lean)

## Verified Core Results
1. **Triggered + Clean-KL + Post-KL Composite Loss (`eq:objective`):** Exact rational checks on `L(delta) = L_CE + alpha_t * L_KL_clean + alpha_t * (1/10) * L_KL_post`, verifying `alpha_t in [0, 1]` piecewise-linear first-half warmup (`min(1, 2t/T)`), nonnegativity, and exact bounds.
2. **Contrastive Argument Margin Deficit (`appendix.tex`):** Exact piecewise-linear hinge proxy for `m - Delta_args` where `Delta_args = log P_trig - log P_clean`, verifying monotonicity and zero violation whenever `Delta_args >= m`.
