# Notes on arXiv:2612.07272 — Non-Asymptotic Efficiency Bounds for Contractive Unbiased MCMC

- **arXiv ID:** `2612.07272`
- **Title:** *Efficiency bounds for the coalescing, lagged, unbiased Markov chain Monte Carlo estimator under contractivity*
- **Authors:** Tam\'as P. Papp, Sam Power
- **Domain:** Markov Chain Monte Carlo / Optimal Transport Coupling (`math.ST`, `math.PR`, `stat.CO`)

## Core Mathematical Structure Verified

1. **Order-$p$ Transport Contractivity & Modulo-Remainder $\delta$-Bias Bound (`prop:clue-bias-bound`):**
   Under coupled order-$1$ contractivity $\check{P} \in \check{\mathcal{K}}_{\mathsf{d},1}(\check{\kappa}_1)$ ($\check{\kappa}_1 \in (0, 1]$), lag $L \ge 1$, burn-in $B \ge 0$, window $T \ge 1$, and $1$-Lipschitz observable $f$, partitioning $B \le t < B + T$ across residue classes modulo $L$ gives:
   $$\left|\mathbf{E}\!\left[\widehat{F}^{(\delta)}_{L,B,T}\right] - \pi(f)\right| \le \frac{\delta}{T(1 - (1-\check{\kappa}_1)^L)} \left(q \frac{1-(1-\check{\kappa}_1)^L}{\check{\kappa}_1} + \frac{1-(1-\check{\kappa}_1)^r}{\check{\kappa}_1}\right) \le \delta \frac{\lfloor T/L \rfloor + 1}{\check{\kappa}_1 T} \le \frac{\delta}{\check{\kappa}_1}\left(\frac{1}{L} + \frac{1}{T}\right)$$
   where $q = \lfloor T/L \rfloor$, $r = T \bmod L < L$, and exact coalescence ($\delta = 0$) recovers exact unbiasedness $\mathbf{E}[\widehat{F}^{(0)}_{L,B,T}] = \pi(f)$.

2. **Second-Moment Bias-Correction Contraction (`prop:clue-correction-bound`):**
   Under order-$2$ contractivity $\check{\kappa}_2 \le \check{\kappa}_1 \le \kappa_1$ (by Jensen's inequality), Minkowski and geometric summation across lags yield:
   $$\mathbf{E}\!\left[\left|\Delta \widehat{F}^{(\delta)}_{L,B,T}\right|^2\right] \le \frac{(1 - \check{\kappa}_2)^{2B}}{T^2 \check{\kappa}_2^2} \left(\frac{1 - (1-\check{\kappa}_2)^T}{1 - (1-\check{\kappa}_2)^L}\right)^2 \Delta_0^{(2)},$$
   utilizing the exact algebraic bridge $\frac{1 + r_1^L}{1 - r_1^L} \cdot \frac{1}{1 - r_2^{2L}} \le \frac{1}{(1 - r_2^L)^2}$ since $r_1 = 1 - \check{\kappa}_1 \le 1 - \check{\kappa}_2 = r_2$ and $1 - r_2^{2L} = (1 - r_2^L)(1 + r_2^L)$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_unbiased_mcmc_contractive.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/UnbiasedMcmcContractiveBounds.lean` (`20` constructive `Init`-only theorems in `namespace UnbiasedMcmcContractiveBounds`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
