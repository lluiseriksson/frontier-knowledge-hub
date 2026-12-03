# Coherent Amortized Evidence Synthesis for Hierarchical Bayesian Models: Constructive Lean 4 Universal Sequential-vs-Batch Order Invariance, Universal Precision-Weighted Posterior Shrinkage & Zero-Axiom [] Multi-Group Kernel

- **Original Paper:** Tomoya Wakayama, Sudipto Banerjee, [arXiv:2612.02128](https://arxiv.org/abs/2612.02128)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2040dc5214936805`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bayesian_evidence_synthesis.py`](src/verify_bayesian_evidence_synthesis.py), [`lean/BayesianEvidenceSynthesis.lean`](lean/BayesianEvidenceSynthesis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tomoya Wakayama and Sudipto Banerjee ([arXiv:2612.02128](https://arxiv.org/abs/2612.02128), *Coherent Amortized Evidence Synthesis for Hierarchical Bayesian Models*) introduce coherent amortized synthesis enabling exact recombination of hierarchical Bayesian evidence across data groups and hyperpriors.

## Our Verified Contribution

1. **Universal Canonical-Parameter Sequential-vs-Batch Order Invariance (`(t0+t1)+t2 = (t0+t2)+t1 = t0+(t1+t2)`), Universal Precision-Weighted Posterior Shrinkage (`mu0 <= mu_post <= x1` & `tau0 < tau0 + tau1`) & Zero-Axiom `[]` Multi-Group Synthesis Kernel (`tau = 6, mu = 22/3`) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Bayesian coherence and variance reduction.
2. **Sequential 1->2 vs 2->1 vs Pooled Batch Coherence & Shrinkage Audit (Python `0/0/0`):** certifies exact rational posterior recombination.
