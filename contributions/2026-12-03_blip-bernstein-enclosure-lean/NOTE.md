# BLIP Bernstein-Lifted p-ROA Verification: Constructive Lean 4 Universal Degree-2 Bernstein Partition-of-Unity & Convex-Hull Enclosure, Universal Lifted Taylor-Model Remainder Bound & Zero-Axiom [] Kernel

- **Original Paper:** XueZhou Tang, Yufeng Li, [arXiv:2612.03024](https://arxiv.org/abs/2612.03024)
- **Date (UTC):** 2026-12-03T14:18:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da19c5fb6d6a9465`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_blip_bernstein_enclosure.py`](src/verify_blip_bernstein_enclosure.py), [`lean/BlipBernsteinEnclosure.lean`](lean/BlipBernsteinEnclosure.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

XueZhou Tang and Yufeng Li ([arXiv:2612.03024](https://arxiv.org/abs/2612.03024), *BLIP: Bernstein-Lifted Iterative p-ROA Verification for Stochastic Neural Control Systems with Nonsmooth Controllers*) build layerwise Bernstein Taylor models with remainder lifting to certify probabilistic regions of attraction for ReLU neural controllers.

## Our Verified Contribution

1. **Universal Degree-2 Bernstein Partition of Unity (`(D-t)^2 + 2*t*(D-t) + t^2 = D^2`) & Convex-Hull Value Enclosure, Universal Lifted Taylor-Model Remainder Interval Bound (`|u - p| <= eps`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively sound Bernstein polynomial range enclosure and lifted remainder soundness.
2. **Exact-Q Degree-2 Bernstein Range & ReLU Taylor-Model Enclosure Audit (Python `0/0/0`):** certifies exact rational Bernstein bounds.
