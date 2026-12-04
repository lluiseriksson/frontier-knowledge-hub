# Exact Verification of Sharp Berry–Esseen Bounds for Weakly Dependent Sums under Bartlett Studentization (arXiv:2612.05957)

**Paper:** *Sharp Berry--Esseen bounds for weakly dependent sums under Bartlett studentization* (Zhi-Jun Cai, Chao Lu, Zhuo-Song Zhang, 2026).  
**Primary Breakthrough:** Establishes the optimal $O(n^{-1/2})$ Berry–Esseen rate for the Bartlett-studentized sum $T_{n,b_n} = S_n / (\sqrt{n}\,\widehat{v}_{n,b_n})$ with bandwidth $b_n = \lfloor\sqrt{n}\rfloor$ for general nonstationary, two-sided physically dependent processes requiring only finite third moments ($\sup_i \|X_i\|_3 < \infty$) and linear-weight summability $\sum_{k\in\mathbb{Z}}(1+|k|)\sup_i \|X_i - X_i^{(i-k)}\|_3 < \infty$ (strictly weakening Jirak's $p \ge 6, a > 13/6$ causal assumption), AND proves via a Baire-category stationary Gaussian construction that exponent $1$ is sharp for **every** observation-based studentization denominator.

## Key Verified Claims & Exact Constructions
1. **Bartlett Quadratic Form & Exact Fejér Sum-of-Squares Decomposition (`sec:outline`, lines 474–493):**  
   Verified identically across exact $\mathbb{Q}$ vectors ($n \in \{6,7,8,10,12\}$, $b \in \{2,3,4,5\}$) that $\widehat{v}_{n,b}^2 = \widehat{\gamma}_n(0) + 2\sum_{k=1}^{b-1}(1 - k/b)\widehat{\gamma}_n(k)$ equals $n^{-1} X^\top (\Pi K \Pi) X$ and equals the manifestly nonnegative sliding-block average $\frac{1}{nb}\sum_{r=-(b-1)}^{n-1}\bigl(\sum_{i=\max(0,r)}^{\min(n-1,r+b-1)} (X_i-\bar X_n)\bigr)^2 \ge 0$, confirming shift-invariance $\Pi(X + s\mathbf{1}) = \Pi X$ and scale invariance $T(cU)^2 = T(U)^2$.
2. **Exact Linearization & Randomized Concentration Equivalence (`eq-ab-11`–`eq-ab-15`):**  
   Verified for $Q = q^2 > 0$ that $\sqrt{Q} - 1 - \frac{Q-1}{2} = -\frac{(Q-1)^2}{2(1+\sqrt{Q})^2}$ and $(1+\sqrt{Q})^2 \ge 1$, giving exact equivalence $T(Y) \le x \iff G_x \le x - \frac{x(Q-1)^2}{2(1+\sqrt{Q})^2}$.
3. **Physical-Dependence Covariance Factoring & Block Variance Lower Bound (`eq-ad-01`–`eq-aa-04`):**  
   Formalized $1 + |i-j| \le (1+|i-k|)(1+|j-k|)$ universally over $\mathbb{Z}$, verified the exact weak-stationarity truncation $|\ell\tau^2 - \mathrm{Var}(S_\ell)| \le \sum_h \min(|h|, \ell)|\gamma(h)| \le M_0^2$, and checked the piecewise variance threshold $C_0 = (\ell_0-1)\sigma^2$.
4. **Sharpness Construction Spectral Enclosure & Rank-1 Covariance Perturbation (`sec:lb`):**  
   Verified the Toeplitz covariance eigenvalue bracket $[(7/9)^2, (9/8)^2] = [49/81, 81/64]$ for all $\|c\|_* \le 1/8$, exact zero-denominator reduction $\widetilde{r}_n \le 3 r_n$, and the finite-step difference identities $\|c^{(1)} - c^{(0)}\|_{\ell^1} = t$, $\|c^{(1)} - c^{(0)}\|_{\ell^2}^2 = t^2/b$, and $q_1^2 - q_0^2 = \frac{2t}{b}\sum_{h=1}^H c_h^{(0)} + \frac{t^2}{b}$.

## Verification Files
- [verify_bartlett_berry_esseen.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_bartlett_berry_esseen/verify_bartlett_berry_esseen.py): Pure-stdlib zero-float $\mathbb{Q}$ verifier (`OVERALL: ALL PASS`) producing [cert_bartlett_berry_esseen.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_bartlett_berry_esseen/cert_bartlett_berry_esseen.json).
- [BartlettBerryEsseen.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_bartlett_berry_esseen/BartlettBerryEsseen.lean): 20 zero-dependency, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true` Lean 4.36.0 theorems.
