# Cycle #401 — arXiv:2612.05981: Essential Normality and Schatten Estimates for Polynomial Submodules of the Drury--Arveson Shift

- **Paper:** *Essential normality and Schatten estimates for polynomial submodules of the Drury--Arveson shift* (Lijia Ding, Xiang Fang, Xiang Tang, `arXiv:2612.05981`, `math.FA` — resolves Arveson's ungraded Conjecture B)
- **Total Verified Theorems:** `6,980` (`6,960 -> 6,980`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_drury_arveson_conjecture_b.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_drury_arveson_conjecture_b.json` (`CERT_SHA256=9c0c936979aba88ab9df78dbcc734bc3e5be9e00dcc199b7d4e5c18b89de7570`)
  - Lean 4.36.0 Proof: `DruryArvesonConjectureB.lean` (20 theorems in `namespace DruryArvesonConjectureB`)

## Summary of Formal & Computational Verification

1. **Exact Auxiliary-Variable Logarithmic Realization & Integral Model (`Lem. lem:vector-isometry`, `Lem. lem:weighted-integral-model`):**
   - Verified exact Pochhammer norm identities for both the Drury--Arveson logarithmic scalar realization $\mathcal H_{d+r}(0)$ ($\sigma = 1$: $\|z^\alpha w_j\|^2 = \alpha!/m! = \|z^\alpha e_j\|^2_{H_d^2\otimes\C^r}$) and weighted power kernels ($\sigma > 1$: $(\sigma-1)_{m+1}^{-1} = (\sigma-1)^{-1}(\sigma)_m^{-1}$), alongside the unitary weight identities $\frac{(\sigma+2k)_m}{(\sigma)_m} = \frac{(m+\sigma)_{2k}}{(\sigma)_{2k}}$ and logarithmic $\frac{(2k)_m}{(m-1)!} = \frac{(m)_{2k}}{(2k-1)!}$.
2. **Coordinate Corner Block Compression & Bergman Self-Commutator (`Sec. sec:operator-reduction`, `Sec. sec:calkin`):**
   - Verified on an explicit invariant $4\times 4$ block operator over $\mathbb Q$ the compression formulas $[S_i^*, S_j] = P_Q [Z_i^*, Z_j]|_Q - T_i^* T_j$ and $[V_i^*, V_j] = P_E [Z_i^*, Z_j]|_E + T_j T_i^*$, plus the Bergman diagonal self-commutator identity $\frac{\alpha_j+1}{m+\lambda} - \frac{\alpha_j}{m+\lambda-1} = \frac{m+\lambda-1-\alpha_j}{(m+\lambda)(m+\lambda-1)} \in (0, (m+\lambda)^{-1}]$.
3. **Three-Generator $\mathcal S_{2,\infty}$ Endpoint Family $J_a = (u^2, uv, v^2 - a(x,y)u)$ (`Thm. thm:family-endpoint`):**
   - Exhaustively verified associativity of the free rank-3 module over $\C[x,y]$ across all 27 basis triples and three values of $a$, exact coupled sector weight operator $K_l^2 = \frac{2}{l+2} \ge \frac{1}{l+1}$, exact step difference $\frac{(K_l^2 - K_{l-1}^2)^2}{K_{l-1}^2} = \frac{2}{(l+2)^2(l+1)}$, exact homogeneous polynomial commutator $[B, M_{a_j}] h_l = \frac{(\partial_\xi a_j) h_l - j a_j B h_l}{l+j+1}$, and codimension identity $4\sum_{l=0}^{L-1}(l+1) = 2L(L+1)$.
   - Verified strict vs endpoint Schatten threshold ($H_{64} > 9/2$ divergence at $\mathcal S_2$ vs telescoping $\sum_{n=1}^{64} n^{-2} < 2 - 1/64$ convergence for $p > \kappa$).
