# Spatiotemporally Robust STL Motion Planning via MILP: Constructive Lean 4 Quantitative STL De Morgan Duality, 1-Lipschitz Disturbance Bound & Big-M MILP Soundness

- **Original Paper:** Aron Karakai & Lars Lindemann, [arXiv:2612.02197](https://arxiv.org/abs/2612.02197)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`54644dacacf39861`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_stl_milp_robustness.py`](src/verify_stl_milp_robustness.py), [`lean/STLMilpRobustness.lean`](lean/STLMilpRobustness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aron Karakai and Lars Lindemann ([arXiv:2612.02197](https://arxiv.org/abs/2612.02197), *Spatiotemporally Robust Motion Planning for STL Tasks using Mixed-Integer Linear Programming*) encode spatiotemporal robustness (STR) Pareto curves for Signal Temporal Logic (STL) motion planning as MILPs.

## Our Verified Contribution

1. **Quantitative STL De Morgan Duality, Universal 1-Lipschitz Disturbance Margin & Big-M MILP Encoding Soundness (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY discrete-time STL formula `φ` (`pred, neg, conj, disj, shift`): (a) exact De Morgan duality `rob s t (neg (conj φ ψ)) = rob s t (disj (neg φ) (neg ψ))`; (b) universal 1-Lipschitz spatial disturbance bound: if `|s'(τ) - s(τ)| <= δ` for all `τ`, then `|rob s' t φ - rob s t φ| <= δ` (guaranteeing robust satisfaction whenever `rob s t φ >= δ`); and (c) exact Big-M MILP binary indicator soundness for `r >= ρ - M * (1 - z)`.
2. **157-Check Quantitative STL & Big-M MILP Audit (Python `0/0/0`):** Audits 4 De Morgan checks, 32 disturbance-Lipschitz checks across nested `G`/`F` formulas, and 121 Big-M MILP indicator constraints.
