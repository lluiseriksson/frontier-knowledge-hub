# Notes on arXiv:2612.08605 — Unbounded Sequential Bell Nonlocality Sharing in Continuous-Variable Systems

- **arXiv ID:** `2612.08605`
- **Title:** *Sequential sharing of Bell nonlocality in continuous-variable systems*
- **Domain:** Quantum Information / Bell Nonlocality / Continuous Variables (`quant-ph`)

## Core Mathematical Structure Verified

1. **Unsharp Pseudospin Sharpness Recursion & Arbitrarily Long CHSH Sharing (`eq:eta_recursion`, `thm:unbounded_cv_unsharp`):**
   For any bipartite CV state with pseudospin correlation singular values $u_1 = 1$ and $u_2 = \kappa_\rho^2 > 0$, fixing Alice's angle $\varphi \in (0, \pi/4]$ and margin $\delta > 0$ defines the unsharp sequence:
   $$\eta_k(\varphi) = (1+\delta)\frac{2^{k-1} - \cos\varphi\, R_k(\varphi)}{\sqrt{u_2}\sin\varphi}, \qquad R_k(\varphi) = \prod_{j=1}^{k-1}\left(1 + \sqrt{1 - \eta_j^2(\varphi)}\right), \quad R_1 = 1.$$
   When $\cos\varphi = \frac{m^2 - 1}{m^2 + 1}$ and $\sin\varphi = \frac{2m}{m^2 + 1}$, the initial threshold simplifies rationally to $\eta_1 = \frac{1+\delta}{|\kappa_\rho| m}$, permitting exact rational Pythagorean trajectories $\eta_1 < \eta_2 < \cdots < 1$ violating $\mathcal{I}_k > 2$ with zero floats.

2. **Strict Depth Cutoff Under Imperfect Longitudinal Correlation ($u_1 < 1$, `eq:depth_bound_chsh`, `eq:depth_bound`):**
   Whenever $u_1 < 1$, Cauchy--Schwarz bounds every sequential CHSH value by:
   $$\mathcal{I}_N \le 2\sqrt{u_1}\cos\varphi + 2^{2-N}\sqrt{u_2}\sin\varphi \le 2\sqrt{u_1 + 4^{1-N}u_2},$$
   forcing $\mathcal{I}_N > 2 \implies u_1 + 4^{1-N} u_2 > 1 \implies 4^{N-1} < \frac{u_2}{1 - u_1}$, so no unsharp strategy can exceed depth $N_{\max} = \lceil \frac{1}{2}\log_2 \frac{u_2}{1-u_1} \rceil$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_cv_sequential_bell_sharing.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/CvSequentialBellSharing.lean` (`20` constructive `Init`-only theorems in `namespace CvSequentialBellSharing`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
