# Family-Conditioned HMMs for Cross-Architecture OOD Monitoring: Constructive Lean 4 Universal 2-State HMM Stochastic Mass Conservation, Universal Threshold Severity-Discretization Monotonicity & Zero-Axiom [] 5.25x Alignment Kernel

- **Original Paper:** Hrishikesh Karmarkar, Mohammad Afzal, Sayantan Saha, [arXiv:2612.03863](https://arxiv.org/abs/2612.03863)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`702a2ff22d6b7b81`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_family_hmm_ood_monitor.py`](src/verify_family_hmm_ood_monitor.py), [`lean/FamilyHmmOodMonitor.lean`](lean/FamilyHmmOodMonitor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hrishikesh Karmarkar, Mohammad Afzal, and Sayantan Saha ([arXiv:2612.03863](https://arxiv.org/abs/2612.03863), *Family-Conditioned Hidden Markov Models for Cross-Architecture Out-of-Distribution Monitoring*) discretize per-layer activation anomaly scores into ordered severity sequences for family-level HMM OOD detection (5.25x within-family alignment, <= 0.009 LOO AUROC gap).

## Our Verified Contribution

1. **Universal 2-State HMM Row-Stochastic Mass Conservation (`(v0*p00 + v1*p10) + (v0*p01 + v1*p11) = (v0 + v1)*D`), Universal Threshold Severity-Discretization Monotonicity (`s1 <= s2 -> sev(s1) <= sev(s2)`) & Zero-Axiom `[]` `5.25x` Alignment Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively HMM probability conservation and monotone anomaly quantization.
2. **Exact-Q HMM Transition Conservation & `<= 9/1000` AUROC Gap Audit (Python `0/0/0`):** certifies exact rational HMM dynamics.
