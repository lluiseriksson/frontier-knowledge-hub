# arXiv:2611.35630 — Representation-Independent Second-Moment Barrier for Nonadaptive Cyclic Forrelation

- **Paper**: *A Representation-Independent Second-Moment Barrier for Nonadaptive Cyclic-Forrelation Estimators* (Mingda Wan, Deyuan Liu, Yihao Hu, Westlake University, 2026).
- **Problem**: $k$-oracle Cyclic Forrelation trace $T_k(f_1,\dots,f_k) := \frac{1}{N} \operatorname{Tr}(D_{f_1} H^{\otimes n} \cdots D_{f_k} H^{\otimes n})$ for Boolean oracles $f_j : \mathbb{F}_2^n \to \{-1, +1\}$, $N = 2^n$.

## 1. Core Mathematical Results

1. **Flat Walsh Spectrum & Normalization (Eqs. 2–4, App. A)**:
   - Full-degree expansion $T_k(f) = \sum_{x \in (\mathbb{F}_2^n)^k} a_x W_x(f)$ with $a_x = N^{-k/2-1}\prod_{j=1}^k (-1)^{x_j \cdot x_{j+1}}$ ($x_{k+1}:=x_1$).
   - Flat coefficient magnitude $|a_x| = N^{-k/2-1}$, hence $\|T_k\|_{2,\text{Unif}}^2 = N^k \cdot N^{-k-2} = N^{-2}$ and $\|T_k\|_{1,\text{Fourier}} = \sum_x |a_x| = N^{k/2-1}$.

2. **Representation-Independent Second-Moment Barrier (Thm. 1, Prop. 1, Cor. 1–2)**:
   - For ANY nonadaptive estimator $G_R(f)$ with internal randomness $R \perp f$, arbitrarily correlated query sets $Q_j(R)$ (`|Q_j(R)| <= q_j` a.s.), arbitrary nonlinear postprocessing, mean $h := \mathbb{E}_R[G_R]$, and normalized overlap $\operatorname{Corr}(h, T_k) := N^2 |\langle h, T_k \rangle_{\text{Unif}}|$:
     $$\mathbb{E}_{R,f}[G_R(f)^2] \ge \frac{N^{k+2}}{B} |\langle h, T_k \rangle_{\text{Unif}}|^2 = \frac{N^{k-2}}{B} \operatorname{Corr}(h, T_k)^2, \qquad B := \prod_{j=1}^k q_j.$$
   - Exact tightness with constant $1$ is attained by independent Horvitz--Thompson Cartesian-product sampling ($S_+ = (\mathbb{F}_2^n)^k$, constant $c_{R,x}$ on $E_x$, $\mu_x = \lambda \pi_x a_x$, no lower-degree Walsh leakage).
   - **Total-query AM--GM form**: if $\sum_{j=1}^k |Q_j(R)| \le T$ a.s., then $B \le (T/k)^k$ gives $\mathbb{E}[G_R^2] \ge k^k N^{k-2} \operatorname{Corr}(h, T_k)^2 / T^k$.
   - **$L_2$-near-unbiased barrier (Thm. 2)**: $\|h - T_k\|_{2,\text{Unif}} \le \eta$ gives factor $(1 - N\eta)_+^2$, which cleanly vanishes at the zero-query threshold $\eta = 1/N$ (explaining why biased $k=3$ algorithms can sit below $N^{1/3}$).
   - **Odd-cycle scale (Cor. 2)**: For $k = 2m+1 \ge 5$, if $q_j \le N^{1-1/m}$ then $\mathbb{E}[G_R^2] \ge \operatorname{Corr}(h, T_k)^2 N^{1/m}$ (`(2m-1) - (2m+1)(1-1/m) = 1/m`). Bounded second moment + $\operatorname{Corr} = \Omega(1)$ forces $\max_j q_j = \Omega(N^{1-2/k})$ (at $k=5$: $N^{3/5}$ vs. $N^{1/2}$).

3. **Unbiased Heavy-Tailed Separation & Signed Collision Bridge (Prop. 2–3)**:
   - Adding 1 random tuple probe per oracle with probability $p \in (0,1)$ converts any bounded constant-error estimator (`|G| <= C`) into an exactly unbiased one with second moment $\ge \frac{1}{p} \max\{N^{k-2} - 2(1-p)C/N, (\sqrt{N^{k-2}}-(1-p)C)_+^2\} \ge \frac{1}{2p} N^{k-2}$ when $C \le \frac{1}{4}N^{k-1}$.
   - **Collision-gated bridge**: Outside bad event $\mathcal{E}$ ($\tau \perp \sigma \mid \neg\mathcal{E}$), $|\mathbb{E}[\sigma Z]| \le 2\mathbb{P}[\mathcal{E}]$ ($\le \mathbb{P}[\mathcal{E}]$ if $\mathcal{E} \perp \sigma$), with factor $2$ tight.

4. **Complementary-Subspace $T_6 / T_7$ Ensemble & Adaptive $N^{1/4}$ Ceiling (Prop. 4–7, Lem. 1)**:
   - Alternating unitaries with $L$-periodic $(\phi, \psi)$ and $M = L^\perp$-periodic $(A, B)$ satisfy $W_6 = \sigma I$ ($T_6 = \sigma$) and quadratic-cap lift $T_7 = \sigma c_n$ with $|c_n| = 1/2$ ($n$ even) or $1/\sqrt{2}$ ($n$ odd).
   - Queried $f_6$-edges form a vertex-disjoint matching with quotient alignment bound $\mathbb{P}[\mathcal{E}_{\text{align}} \mid L, Y] \le \min\{1, q_2 q_4 q_6 2^{\operatorname{rk}_{\text{aff}}(L,Y)} / s^2\}$.
   - Despite $W_6 = \sigma I$, period-finding + differential birthday collisions recover $\sigma$ adaptively in $n^{O(1)} N^{1/4}$ queries, bounding this ensemble cleanly at the known $\Omega(N^{1/4})$ adaptive barrier.
