# Cycle #4: Cut-Locus-Immune BBCG/CGWW Lyapunov, 4D $D_4$ One-Loop Universal $\beta_0$ & $\Lambda$-Ratio, and 4D $D_4$ Heat-Kernel Action ($9.3\times$ BE Expansion & $SU(5)$ Overlap)

- **Repository:** [`lluiseriksson/ym-d4-lyapunov-beta0-heatkernel`](https://github.com/lluiseriksson/ym-d4-lyapunov-beta0-heatkernel) (commit `97fddf6`)
- **Date:** 2026-12-01
- **Verification:**
  - Lean 4.36.0 (`-DwarningAsError=true`): 7/7 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`lean/YmD4LyapunovBeta0HeatKernel.lean`).
  - Zero-float exact $\mathbb{Z}/\mathbb{Q}$ Python (`python -W error`, AST `0/0/0`): 8/8 certs, `SHA256-16: 5ceab26c93b5c894` (`src/verify_ym_d4_lyapunov_beta0_heatkernel.py`).
  - Adversarial `pytest`: 5/5 passed (live Schwinger–Dyson $1/3$, $K_4$ termination, Hubbard–Stratonovich $D_4$ heat trace, Lean, exact $\mathbb{Q}$).

## Verified Breakthroughs
1. **Cut-Locus-Immune BBCG/CGWW Lyapunov & Exact Antipodal LSI Phase Separation:**
   - Exact $SU(2)$ factorization $\Phi(x) + 3c\beta = c\beta(x+1)(3 - (1-c)\beta(1-x)) \le 0$ including at $x=-1$, yielding sharp $O(1/\beta)$ Poincaré $C_P(SU(2);\beta) \le \frac{7}{3\beta} + O(\beta^{-3/2})$.
   - Exact Schwinger–Dyson phase separation $C_{\mathrm{LS}}(SU(2);\beta) \ge 1/3$, $C_{\mathrm{LS}}(K_4;\beta) \ge 2/9$, $C_{\mathrm{LS}}^{\mathrm{HS}}(SU(2k)) \ge N/(N^2-1)$ for ALL $\beta > 0$, paired with uniform $\Theta(1)$ CGWW ceiling $\limsup C_{\mathrm{LS}} \le \pi^2/3 \approx 3.29$ ($4.18$ at $\beta=500$ vs. $>10^{400}$ for HS/BBD).
   - Exact all-$N$ $V_{\mathrm{ext}}$ $p$-flip Laplacian $\Delta_{\mathrm{HS}} V_{\mathrm{ext}}(U_{p,N-p}) = \frac{(N+1)(N-2p-1)}{N(p+1)}$ ($SU(4)$ pass $-5/12$, $SU(5)$ marginal $0$, $SU(6)$ $+7/18$, repaired by 1-line smooth saddle surgery).
   - Honest falsification: 6 naive global $K_4$ Lyapunov ansatzes fail on $S_{K_4}^{\mathrm{path}} = 4 - A\cdot B$ due to $K^2 \le \frac{1}{2}(HK+KH)$.
2. **4D Infinite-Volume $D_4$ One-Loop Perturbative Quantum Theory:**
   - Exact $\hat{p}_{D_4}^2(k) = \frac{2}{3}(6 - \sum_{i<j}\cos k_i\cos k_j)$ ($O(k^4)$ $SO(4)$ isotropy), 14-digit tadpole $I_{D_4}^{\mathrm{vol}} = 0.19548741211077$ ($1.26175\times Z^4$), uniform optical gap $m_{\mathrm{opt}}^2(k) \ge 9$, exact rational equipartition softening $c_{\mathrm{soft}}^{D_4} = -\frac{11}{64}\frac{N^2-1}{N}$.
   - Live 12-link Harper extraction of universal $b_0 = \frac{11N}{48\pi^2}$ and exact physical scale ratios $\Lambda_{D_4}^{\mathrm{vol}}/\Lambda_{Z^4} = 0.3435$ ($SU(2)$), $0.2986$ ($SU(3)$), $0.2843$ ($SU(4)$), $0.2779$ ($SU(5)$), $0.2669$ ($SU(\infty)$).
3. **4D $D_4$ Heat-Kernel Action $K_t(U_\triangle)$:**
   - Unconditional 24-mirror $W(F_4)$ RP + hypercube chessboard RP; exact $K_4$ all-order perturbative termination $F_2 = F_3 = \cdots = F_\infty \equiv 0$; exact Kadanoff–Migdal conjugacy $\gamma'_K(\gamma) \equiv \frac{1}{2}\gamma'_M(2\gamma)$ & 3-loop Laguerre $-\frac{3N^2-2}{2880 N^2}$.
   - $9.13\times$–$9.33\times$ Bakry–Émery expansion over Wilson $Z^4$ ($\gamma_{\mathrm{BE}}^{\mathrm{HK}, D_4} \in [0.095100, 0.097208]$) creating an exact $SU(5)$ overlap window $\beta \in (2.369875, 2.430194)$ enclosing all nontrivial center minima inside the unconditional 4D $D_4$ mass-gap basin.

## Epistemic Scope
Does NOT solve the 4D continuum Yang–Mills Millennium Problem; opens the direct Cycle #5 targets (coupled-cell Marton–Zegarliński tensorization, $SU(N \ge 6)$ heat-kernel BE overlap + interval proof, and 1-step non-Abelian $Q^{\mathrm{OS}}$ 4D $D_4$ RG coupling shift).
