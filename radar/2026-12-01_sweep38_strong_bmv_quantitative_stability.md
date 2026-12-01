# Radar #41 (Sweep #38) — Quantitative Strong-BMV Commutator Stability, Exact Phase-Boundary Monotonicity, & Indefinite $\Theta(\frac{\ln m}{m})$ Separation (`arXiv:2611.37945v1`)

- **Date:** 2026-12-01
- **Opportunity ID:** `OPP-2026-12-01-53`
- **Contribution #:** 45 (`contributions/2026-12-01_strong-bmv-quantitative-stability/`)
- **Target Paper:** *Strong Bessis–Moussa–Villani property, commutation of operators, and applications*, `arXiv:2611.37945v1` (27 Nov 2026).

## Original Results Proved & Verified
1. **Single-$m$ Quantitative Strong-BMV Stability (PSD $A, B \succeq 0$):** If $S_{m,1}(A, B) \succeq 0$ for a **single** $m \ge 2$, then $\|[A, B]\|_F^2 \le \frac{6}{m^2 - 1}\|A\|_{\mathrm{op}}^2((\operatorname{Tr} B)^2 - \operatorname{Tr}(B^2))$ (spectrum-independent, dimension-free, sharp $O(1/m)$ rate; exact $m = 2$ golden-ratio ceiling $10\sqrt{5} - 22$ via $\mathbb{Z}[\sqrt{5}]$ factorization; asymptotic constant $c_* = \sup_{u>0} 4u^4/\sinh^2 u \approx 4.881032$).
2. **Indefinite $A = A^*$ Sharp Dichotomy:** A **single even $m = 2k \ge 2$** with $S_{2k,1}(A, B) \succeq 0$ already forces $B|_{\mathcal{H}_-} = 0$ (sharpening Theorem `Tnxn`) and restores the $O(1/m)$ commutator bound, whereas a **single odd $m = 2k+1 \ge 3$** suffers an exact $\Theta(\frac{\ln m}{m})$ logarithmic penalty for $\|[A^2, B]\|_F$ (explicit witnesses beating $6/(m^2-1)$ by $5\times..32\times$ for $m = 5..101$).
3. **Exact Phase-Boundary Monotonicity & Constructive Single-Step Sharpness of Theorem `Tfinite`:** Exact positive-coefficient factorization $m\sum_{j=0}^m t^{2j} - (m+1)\sum_{j=0}^{m-1} t^{2j+1} = (1-t)^2 \sum c_{m,k} t^k$ ($c_{m,2r}=(r+1)(m-r)>0$) proves $\eta_m(\rho) > \eta_{m+1}(\rho)$ strictly for all $m \ge 1, \rho \in (0, 1)$, giving explicit single-step flip witnesses at every $M \ge 1$.
4. **Higher-Order $l = 2$ Exact $2 \times 2$ Formula:** Exact closed form for $S_{m,2}(A, B)$ verified against $\binom{m}{2}$-word sums ($m=2..7$) with strict $\det S_{m,2} < 0$ at $\eta = 1$ ($m \ge 3$).

## Verification Artifacts
- **Verifier:** `contributions/2026-12-01_strong-bmv-quantitative-stability/src/verify_strong_bmv_stability.py` (`python -W error`, AST-pure `0/0/0`, `SHA256-16: dcac8cc9c421943c`, **`OVERALL: ALL PASS`**).
- **Lean 4.36.0:** `contributions/2026-12-01_strong-bmv-quantitative-stability/lean/StrongBMVStability.lean` (`-DwarningAsError=true`, **9/9 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
