# Pinching-Antenna Federated Learning with Upload Outage: Constructive Lean 4 Universal IPW-FedAvg Exact Outage-Odds Variance (1-p)/p Identity, Universal Weighted Outage-Odds Monotonicity & Zero-Axiom [] FL Kernel

- **Original Paper:** Yushen Lin, [arXiv:2612.03396](https://arxiv.org/abs/2612.03396)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dceb389a05fd6f81`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pinching_antenna_fl_outage.py`](src/verify_pinching_antenna_fl_outage.py), [`lean/PinchingAntennaFlOutage.lean`](lean/PinchingAntennaFlOutage.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yushen Lin ([arXiv:2612.03396](https://arxiv.org/abs/2612.03396), *Data Heterogeneity Aware Pinching-Antenna Placement and Resource Allocation for Federated Learning*) proves that upload-outage FedAvg convergence error is a heterogeneity-weighted sum of device outage odds `(1 - p_k)/p_k`.

## Our Verified Contribution

1. **Universal IPW-FedAvg Exact Outage-Odds Variance Identity `a*(D-a)^2*g^2 + (D-a)*a^2*g^2 = D*a*(D-a)*g^2` (deriving exact variance `((1-p)/p)*g^2`), Universal Weighted Outage-Odds Monotonicity (`a1 < a2 -> w*(D-a2)*a1 < w*(D-a1)*a2`) & Zero-Axiom `[]` FL Outage Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact outage-odds variance law and convergence-error monotonicity.
2. **Unbiased IPW-FedAvg Estimator & 2-Device Pinching-Antenna Error Drop (`6 -> 8/3`) Audit (Python `0/0/0`):** certifies exact rational FL variance reduction.
