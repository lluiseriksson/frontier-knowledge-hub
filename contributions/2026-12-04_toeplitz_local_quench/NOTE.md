# Exact Verification of Fast Exact Local-Quench Dynamics via Toeplitz Principal Minors (arXiv:2612.04961)

**Paper:** *Fast Exact Local-Quench Dynamics via Toeplitz Principal Minors* (Minsu Park & Eun-Gook Moon, KAIST, 2026).  
**Primary Breakthrough:** Proves that the sequence of Gaussian local-quench Loschmidt determinants $\mathcal{L}_j(t_l) = \sqrt{\det T_l}$ at successive real times $t_l = l\Delta t$ is NOT independent, but equals the leading principal minors of a single $pm \times pm$ block-Toeplitz matrix $T_m = P_m(I - K G_0)P_m$ acting solely in the local $p$-mode scattering sector. A single sweep of time-domain block Levinson–Trench–Wiggins recursion drops complexity from $O((Jt_{\max}) N_s^3)$ to $O(N_s^3 + (Jt_{\max})^4)$, and an exact spectral generating-function reformulation ($F_s, E_s$) in $n_b \propto Jt_{\max}$ energy bins reduces observed scaling further to $O(N_s^3 + (Jt_{\max})^3)$.

## Key Verified Claims & Exact Algebraic Reproductions
1. **Block-Triangular Reduction to the Local Active Sector (`eq:contour_det`–`eq:projected_det`):**  
   Constructed full $(N_s m) \times (N_s m)$ complex-rational ($\mathbb{Q}[i]$) operators $I - K G_0$ with local rank-$p$ scattering kernel $K = P_m K P_m$ ($N_s = 4, p = 2, m = 6$, exact Cayley propagator $z_\lambda = (1 - i\Delta t\,\epsilon_\lambda)^{-1}$) and verified $\det(I - K G_0) = \det T_m$ identically in exact arithmetic.
2. **Exact Non-Hermitian Block-Toeplitz Levinson Recursion & Leading Principal Minors (`eq:bordering`–`eq:det_update`):**  
   Verified $(T_m)_{i,j} = \mathcal{A}_{i-j}$ bordering symmetry, forward/backward systems $T_s \mathbf{f}_s = \widehat{I}_1$, $T_s \mathbf{b}_s = \widehat{I}_s$, Schur-complement updates $\Delta_s^f = I - \epsilon_s^b\epsilon_s^f$, $\Delta_s^b = I - \epsilon_s^f\epsilon_s^b$, and exact agreement of $D_{l+1} = D_l / \det[(\mathbf{b}_{l+1})_{l+1}]$ against independent Gaussian elimination determinants $\det T_l$ for every $l = 1,\dots,m$.
3. **Exact Mode-Space Generating-Function Recursion (`eq:339-347`):**  
   Verified pointwise identity across all eigenmodes $\lambda$ and steps $s = 1,\dots,m-1$ between the direct polynomial sum $(F_s(\epsilon_\lambda), E_s(\epsilon_\lambda)) = \sum_{k=1}^s ((\mathbf{f}_s)_k, (\mathbf{b}_s)_k) z_\lambda^k$ and the closed mode-space recursion $F_{s+1}(z) = (F_s(z) - z E_s(z)\epsilon_s^f)(\Delta_s^f)^{-1}$, $E_{s+1}(z) = (z E_s(z) - F_s(z)\epsilon_s^b)(\Delta_s^b)^{-1}$.
4. **Asymptotic Complexity Crossovers ($O((Jt_{\max}) N_s^3)$ vs $O(N_s^3 + m^2 p^3)$ vs $O(N_s^3 + m n_b p^3)$):**  
   Formalized the exact arithmetic operation sums $\sum_{s=1}^m s p^3 = \frac{m(m+1)}{2}p^3$, $m = (J t_{\max})^2$ -> $m^2 \le (J t_{\max})^4$, and $m n_b \le (J t_{\max})^3$ in Lean 4.36.0.

## Verification Files
- [verify_toeplitz_local_quench.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_toeplitz_local_quench/verify_toeplitz_local_quench.py): Zero-float $\mathbb{Q}[i]$ exact verifier (`OVERALL: ALL PASS`) producing [cert_toeplitz_local_quench.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_toeplitz_local_quench/cert_toeplitz_local_quench.json).
- [ToeplitzLocalQuench.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_toeplitz_local_quench/ToeplitzLocalQuench.lean): 20 zero-dependency, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true` Lean 4.36.0 theorems.
