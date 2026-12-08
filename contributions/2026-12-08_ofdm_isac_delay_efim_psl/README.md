# Exact Delay EFIM and Cutting-Plane Peak-Sidelobe Control for OFDM-ISAC (arXiv:2612.08062)

- **Source:** Muhammad Jazib, Ahmed Mustafa, Ayesha Mohsin, Sufyan Bin Shahid, *Exact Delay EFIM and Cutting-Plane Peak-Sidelobe Control for OFDM-ISAC Power Allocation* ([arXiv:2612.08062](https://arxiv.org/abs/2612.08062))
- **Python verifier:** [verify_ofdm_isac_delay_efim_psl.py](verify_ofdm_isac_delay_efim_psl.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [OfdmIsacDelayEfimPsl.lean](lean/OfdmIsacDelayEfimPsl.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact unknown-amplitude delay effective Fisher information $G(P) = S_2 - S_1^2/S_0$ satisfying $0 \le G(P) \le S_2(P)$, with equality iff spectral centroid $\bar{f}_P = S_1/S_0 = 0$.
2. Single-subcarrier collapse ($G(P) = 0$ even when $S_2(P) = 40 > 0$) and Jensen concavity of the perspective EFIM $G(P)$, making $G(P) \ge \Gamma_J$ a tractable convex constraint.
3. Dense-grid cutting-plane peak-sidelobe (PSL) refinement monotonicity shrinking sampled SOC violations down to $0\%$.
