# Sticky Manifold PDMC for Bayesian Model Averaging: Constructive Lean 4 Universal Spike-and-Slab Law of Total Variance, Reversible Sticky Detailed-Balance Stationarity & Zero-Axiom [] Posterior-Odds Kernel

- **Original Paper:** Hirofumi Shiba, Luke Hardcastle & Kengo Kamatani, [arXiv:2611.17008](https://arxiv.org/abs/2611.17008)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95db81bc56f698e4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sticky_pdmp_bma.py`](src/verify_sticky_pdmp_bma.py), [`lean/StickyPDMPBMA.lean`](lean/StickyPDMPBMA.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hirofumi Shiba, Luke Hardcastle, and Kengo Kamatani ([arXiv:2611.17008](https://arxiv.org/abs/2611.17008), *Sticky Manifold Piecewise Deterministic Monte Carlo for Bayesian Model Averaging*) introduce sticky manifold PDMP constructions to sample mixed discrete-submodel / continuous-parameter BMA posteriors.

## Our Verified Contribution

1. **Universal Spike-and-Slab BMA Law of Total Variance, Sticky Detailed-Balance -> Stationarity & Zero-Axiom `[]` Posterior-Odds Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal cleared BMA Law of Total Variance `D*P*(v + mu^2) - (P*mu)^2 = D*P*v + P*(D - P)*mu^2`; (b) universal 3-state reversible sticky detailed-balance stationarity theorem (`pi_i P_{ij} = pi_j P_{ji}` + row sums `= D` implies `(pi * P)_j = D * pi_j`); and (c) **ZERO-AXIOM `[]`** exact posterior-odds & sticky-boundary flux balance kernel.
2. **5-Weight Exact Rational 5x5 Sticky Markov-Chain Stationarity & 9-Config BMA Odds/LTV Audit (Python `0/0/0`):** Verifies exact detailed balance and exact spike-mass invariance `pi * P == pi` across 5 spike weights `w_0 in [1/10, 9/10]` plus 9 BMA posterior audits.
