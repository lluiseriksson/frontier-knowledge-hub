# Notes on arXiv:2612.08603 — MKS Disk Measures & Up-to-Constants Brownian Loop-Soup Crossing Bounds

- **arXiv ID:** `2612.08603`
- **Title:** *Malliavin-Kontsevich-Suhov measures on the disk and the crossing probability for Brownian loop soups*
- **Domain:** Conformal Probability / Schramm–Loewner Evolution / Brownian Loop Soups (`math.PR`)

## Core Mathematical Structure Verified

1. **Conformal Crossing Scaling & Central-Charge Window (`thm:limit`, `thm:dist-tail`):**
   For $c \in (0, 1]$, a Brownian loop soup $\mathcal{L}_{\mathbb{D}}$ on $\mathbb{D}$ of intensity $c/2$ and a simply connected origin neighborhood $U \subset \mathbb{D}$ obey the two-sided crossing probability estimate:
   $$C_2 |\log \varepsilon|^{-1 + \frac{c}{2}} \le \mathbb{P}(\partial U \leftrightarrow \varepsilon \mathbb{D}) \le C_1 |\log \varepsilon|^{-1 + \frac{c}{2}},$$
   with positive exponent $1 - \frac{c}{2} \in [\frac{1}{2}, 1)$. Alongside the disk exhaustion formula (`eq:D-limit`) weighted by $(1 - \frac{c}{2})^{-1} \in [1, 2]$, the result provides an independent uniqueness bridge for MKS measures on $c \in (0, 1]$.

2. **Polarity Criterion & Sharp Constant Identity (`cor:polar`, `eq:const`):**
   If $\mathbb{D} \setminus U$ is polar for clusters of $\mathcal{L}_{\mathbb{D}}$, then $\mu_{\mathbb{D}}^0[\ell \not\subset U] = 0$. Conversely, under sharp asymptotics $\mathbb{P}(\partial U \leftrightarrow \varepsilon \mathbb{D}) = C_U |\log\varepsilon|^{-1+c/2}(1+o(1))$, Koebe's $1/4$ theorem links the asymptotic constant directly to total MKS loop mass:
   $$\lambda_0 \pi C_U = \left(\sin\frac{\pi c}{2}\right) \mu_{\mathbb{D}}^0[\ell \not\subset U],$$
   which reduces at $c = 1$ ($\sin(\pi/2) = 1$) to $C_U = \frac{1}{\lambda_0\pi}\mu_{\mathbb{D}}^0[\ell \not\subset U]$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_mks_disk_crossing.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/MksDiskBrownianLoopSoup.lean` (`20` constructive `Init`-only theorems in `namespace MksDiskBrownianLoopSoup`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
