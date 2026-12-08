# Cycle #1452 — Efficient Pretty Good Measurements for Generalised Coherent States

- **Source:** [arXiv:2612.07952](https://arxiv.org/abs/2612.07952) (`quant-ph`, `main.tex`)
- **Authors:** Maxwell West, Vladyslav Visnevskyi, Dmitry Grinko
- **Domain:** Quantum Information / Lie Group Representation Theory & State Discrimination

## Core Exact Theorems Verified
1. **Lie-Algebraic Sample Complexity (Lemma 1):** On the uniform orbit $\{\pi_\omega(g)|v^{(\omega)}\rangle\}$ of a compact semisimple Lie group $G$, Schur's lemma collapses the average state to $D_\lambda^{-1} I_{V_\lambda}$, giving $t = O(\varepsilon^{-2}(m + \log(1/\delta)))$ where $m$ counts positive roots $\beta \in \Phi^+$ with $(\omega,\beta) > 0$, strictly satisfying $2m \le 2|\Phi^+| < \dim \mathfrak{g}$ and $m + \dim\mathfrak{h} + (|\Phi^+|-m) + |\Phi^+| = \dim\mathfrak{g}$.
2. **Exact Oblivious Amplitude Amplification (Lemma 2):** Each filter measurement prepares the success flag at exact amplitude $p = \frac{1}{2}$ (independent of input state), so one OAA step yields $3p - 4p^3 = 3(\frac{1}{2}) - 4(\frac{1}{8}) = 1$ (cleared identity $3 \cdot 4 - 4 = 8 = 2^3$).
3. **Quadratic Casimir Second-Highest-Weight Gap:** With $C(\kappa) = (\kappa, \kappa + 2\varrho)$, comparing $\lambda$ to $\mu = \lambda - \alpha$ ($\alpha$ simple, normalized with $(\alpha,\alpha) = 2(\alpha,\varrho)$) gives the exact gap
   $$C(\lambda) - C(\lambda - \alpha) = 2(\lambda, \alpha) > 0.$$
4. **Pure Fermionic Gaussian Tomography Depth (Theorem 2):** Cleared filter-layer complexity satisfies $t \cdot L_{\text{ferm}}(n, t, B) = n^2 (t+n)^2 (n + B)$, scaling at $t = n^2$ as $L_{\text{ferm}} = n^2 (n+1)^2 (n + B) \ge n^5$.
5. **Keyl Mixed-State Measurement Depth (Theorem 3):** On Schur-Weyl irreps $\lambda \vdash t$ inside $(\mathbb{C}^d)^{\otimes t}$, $L_{\text{Keyl}}(d, t, B) = d (t + d^2)^2 (d^2 + t L_d + B)$ is polynomial despite exponential worst-case Weyl dimension $\dim V_\lambda = 2^t$ for $\lambda = (d-1, d-2, \dots, 0)$ (where $2t = d(d-1)$).
