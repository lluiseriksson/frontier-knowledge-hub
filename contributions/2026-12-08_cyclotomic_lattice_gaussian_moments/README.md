# 2612.11351 — Critical Gaussian Moments of Random Cyclotomic Module Lattices

- **Paper:** *Critical Gaussian Moments of Random Cyclotomic Module Lattices*, `arXiv:2612.11351`
- **Core Results Formalized & Verified:**
  1. **Cyclotomic Power-Basis Self-Duality & Residue-Degree Bound (`subsec:residue`, `sec:prelim`)**: For $K_n = \mathbb{Q}(\zeta_{2n})$ ($n = 2^j$), $\operatorname{Tr}(\zeta^k) = n\,\delta_{k,0}$ ($|k| < n$) proves $\mathcal{O}^* = \mathcal{O}$ and lifting-the-exponent $v_2(q^f - 1) = v_2(q-1) + v_2(q+1) + v_2(f) - 1$ for $f = \operatorname{ord}_{2n}(q)$.
  2. **Positive Second-Moment Mixture & Gaussian Binomial Duality (`prop:mixture`, `eq:weightD`, `eq:dualityweights`, `eq:localnorm`)**: Exact `Fraction` verification across $(Q, t, r, j)$ of $w_r(D) Q^{2(t-r)-tj} = w_{t-r}(D^\perp)$, probability partition $A + (Q+1)B + C_0 = 1$, and Poisson weights $(1-p_1)Q^{-r} + p_1 Q^{t-r} = 1$.
  3. **Exceptional Critical Rank-Two Moments (`thm:introcomplete`)**: Verification of the exact moment limits $E[Z_L(s)] \to 1 + e^c$, $E[Z_L(s)^2] \to 1 + 4e^c + e^{2c}$, $\operatorname{Var} Z_L(s) \to 2e^c$ at $t=2, r=1$ ($E=2, E^2=6, \operatorname{Var}=2$ at $s=1$), plus rank-$t$ full-span exponent $A_t = (4t^2 - t - 3)/2$ ($t \ge 3$).
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_cyclotomic_lattice_gaussian_moments.py` -> exact Gaussian binomial, trace-matrix, LTE, and polynomial-moment algebraic checks (`OVERALL: ALL PASS`).
  - `lean lean/CyclotomicLatticeGaussianMoments.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
