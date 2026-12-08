# Cycle #2117 — Anti-Lock Braking Longitudinal Wheel Slip & Invariant Domain (`arXiv:2612.11492`)

- **Paper:** Victor Hugo Pereira Rodrigues, Tiago Roux Oliveira, *Real-time optimization of wheel slip in anti-lock braking: extremum seeking with a unilateral sliding-mode slip loop*, [`arXiv:2612.11492`](https://arxiv.org/abs/2612.11492) (`math.OC`, `eess.SY`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_abs_wheel_slip_domain_invariant.py`](./verify_abs_wheel_slip_domain_invariant.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/AbsWheelSlipDomainInvariant.lean`](./lean/AbsWheelSlipDomainInvariant.lean)

## Verified Core Results
1. **Longitudinal Wheel Slip Ratio Enclosure (`eq:slip`, `eq:D`):** Exact rational checks on $\lambda = \frac{r_2 x_2 - r_1 x_1}{r_2 x_2} = 1 - \frac{r_1 x_1}{r_2 x_2}$ over invariant braking set $\mathcal{D} = \{r_2 x_2 > r_1 x_1 > 0\}$, proving $0 < \lambda < 1$.
2. **Sliding-Mode Normal Force & Disturbance Bounds (`eq:D`, `eq:Fn`):** Exact checks on bounded perturbation interval $0 \le M_1 \le b_1 + b_2$ and cleared normal-force numerator positivity $M_g + s_1 M_1 + s_1 M_{10} + d_1 x_1 > 0$.
