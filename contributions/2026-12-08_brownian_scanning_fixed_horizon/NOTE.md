# Notes on arXiv:2612.07553 — Fixed-Horizon Brownian Scanning via Follow-the-Leader & Follow-the-Runner-Up

- **arXiv ID:** `2612.07553`
- **Title:** *The Brownian scanning problem over a fixed horizon*
- **Authors:** Henri Doerks, Erik Ekstr\"om, Topias Tolonen-Weckstr\"om
- **Domain:** Stochastic Optimal Control / Bayesian Sequential Detection (`math.PR`, `math.OC`)

## Core Mathematical Structure Verified

1. **Measure Change & Dual Posterior Ratio Formulation (`sec:filtering`):**
   Given prior $(\pi_1, \pi_2, \pi_3) \in \Delta_2$ with $\pi_i > 0$ and posterior odds $\Phi_i^u(t) = \Pi_i^u(t)/\Pi_3^u(t)$ ($\phi_i = \pi_i/\pi_3$), changing measure to $\mathbb{Q}^u(\cdot) = \mathbb{P}^u(\cdot \mid \theta=3)$ gives Radon-Nikodym derivative $\frac{d\mathbb{Q}^u_T}{d\mathbb{P}^u_T} = \frac{1+\phi_1+\phi_2}{1+\Phi_1^u(T)+\Phi_2^u(T)}$ and the exact equivalence:
   $$P(T, \pi_1, \pi_2, \pi_3) = \pi_3 V(T, \phi_1, \phi_2), \qquad \pi_3 = (1 + \phi_1 + \phi_2)^{-1}.$$
   Since $\max\{\Phi_1, \Phi_2, 1\} \le 1 + \Phi_1 + \Phi_2$, the value satisfies $\max\{\pi_1, \pi_2, \pi_3\} \le P \le 1$.

2. **Rank-Based Single-Rank Controls & Optimality of FTL and FTRU (`sec:rank`, `verification`):**
   Unlike the fixed-confidence formulation (where Follow-the-Leader can be strictly suboptimal), under fixed horizon $T$ **both** Follow-the-Leader (`FTL`, $(f_1,f_2,f_3)=(1,0,0)$) and Follow-the-Runner-Up (`FTRU`, $(0,1,0)$) attain the optimal value $V = \hat{V}$ via weak solutions driven by perturbed rank reflection:
   $$S_1(t) = \phi_1 \exp\{Z(t)\} \quad (t \le \tau_2), \qquad S_2(t) = (\phi_1\phi_2)^{1/2} \exp\{\tfrac{1}{2}\underline{Z}(t)\} \quad (\tau_2 < t \le \tau_3)$$
   with elastic killing rate $\frac{1}{3}$ on the $(1,1)$ boundary local time $L_2$, generating the three-regime decomposition $\hat{V} = \hat{U}_1 + \hat{U}_2 + \hat{U}_3$. Along the admissible speed sphere $u_1^2 + u_2^2 + u_3^2 = 1$, the HJB generator inequality reads $\mathcal{A}^u\hat{V} - \partial_T \hat{V} = \sum_{i=1}^3 u_i^2 \mathcal{L}_i \hat{V} \le 0$.

3. **Zero-Horizon Boundary Consistency & Follow-the-Loser Suboptimality (`sec:loser`):**
   In the fundamental wedge $1 \le \phi_2 \le \phi_1$, the $T \to 0^+$ asymptotic of $\hat{U}_1 + \hat{U}_2 + \hat{U}_3$ recovers exact terminal payoff $\max\{\phi_1, \phi_2, 1\} = \phi_1$ (both in the interior $\phi_1 > \phi_2 > 1$ and at the uniform apex $\phi_1 = \phi_2 = 1$). Conversely, Follow-the-Loser (`FTLo`) is strictly bounded above by $\pi_1 + \frac{\pi_3 \pi_2}{2\pi_1} < 1$ whenever $\pi_3 \le \pi_2 \le \pi_1$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_brownian_scanning_fixed_horizon.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/BrownianScanningFixedHorizon.lean` (`20` constructive `Init`-only theorems in `namespace BrownianScanningFixedHorizon`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
