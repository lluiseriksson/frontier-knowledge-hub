# Cycle #411: arXiv:2612.05979 — Cosmological Collider Coupling Identifiability: Tree Protection & Loop Lifting

- **Paper:** *Coupling identifiability in cosmological collider physics: Tree protection and loop lifting* ([arXiv:2612.05979](https://arxiv.org/abs/2612.05979), Dong Zhang)
- **Category:** `hep-th`
- **Target Score:** `7,180 / 7,180` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Confluent Vandermonde & Trapezoidal Mass Compensation (`Sec. 3`):**
   - Verified in pure rational arithmetic that $F(m+\delta/2) - F(m-\delta/2) - \frac{\delta}{2}[F'(m-\delta/2) + F'(m+\delta/2)]$ vanishes identically for degree $\le 2$ shapes, reproduces $-\frac{\delta^3}{12} F'''(m)$ **exactly** through quartic shapes ($-1/2000$ at $k=3$ and $-3/1000$ at $k=4$ for $m=3/2, \delta=1/10$), and exhibits its first $O(\delta^5)$ residual at degree 5 ($-4501/400000$).
2. **Alignment Determinant, Bright/Dark Basis & Null-Mode Orthogonality (`Eqs. m:eq:12–m:eq:18`, `Sec. 5.1`):**
   - Evaluated the Jacobian $L$ across the numerical baseline $\theta(\varepsilon) = (1, 1/2, 7/10, 2/5, 1/4 + \varepsilon/2)$: $b_1 = 9/5$, $b_2 = 9/10 + \varepsilon$, yielding exact $\det L = \varepsilon$ identically over $\varepsilon \in \{-1/5, -1/10, 0, 1/10, 1/5\}$.
   - Proved algebraic orthogonality of bright/dark mixing vectors ($n \perp n_\perp$), tree null vectors ($u \perp v_0$), and exact dark cubic vanishing criterion $q_{12} = bt/(1+t)$ (e.g. $c_{\text{crit}} = 3/5, 12/25, 3/4$).
3. **Tree-Level Schur Protection `X K_eff = O(\delta^3)` (`Eq. m:eq:40`):**
   - Propagated exact formal power series through the dark-sector Schur elimination $\mathcal{K}_{\text{eff}} = \mathcal{K}_{\rm b} - \mathcal{C}\mathcal{K}_{\rm d}^{-1}\mathcal{C}$: verified zero coefficients at $\delta^0, \delta^1, \delta^2$, leaving leading cubic term (`2338/375` on benchmark parameters).
4. **Loop Lifting, Contact Shapes & Squeezed Descendants (`Eqs. m:eq:41–m:eq:45`, `Eq. m:eq:8`):**
   - Verified exact preservation of $q_{ii}/a_i$ ratios along the loop-lifting tangent $u = (-a, a, -ha, 0, ha)$, reducing weakest sensitivity order from cubic ($O(\delta^3)$) to quadratic ($O(\delta^2)$).
   - Verified exact contact shapes $C_t(r), C_s(r)$ across $r \in \{1/10, 1/5, 1/2, 1\}$ ($C_t(1)=2/9, C_s(1)=-17/18$) and Gaussian rational $\mathbb{Q}[i]$ descendant coefficients $b(i\frac{3}{2}) = \frac{2529}{5000} + \frac{243}{1250}i$, $d(i\frac{3}{2}) = \frac{127}{10625} - \frac{1239}{10625}i$.

## 2. Verification Artifacts
- [verify_cosmological_collider_identifiability.py](verify_cosmological_collider_identifiability.py): pure-stdlib zero-float verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = 4452c7d3f8bc400b365ade0da744924b8c913b9d7fc0a99bc428b4d553206a09`).
- [CosmologicalColliderIdentifiability.lean](CosmologicalColliderIdentifiability.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_cosmological_collider_identifiability.json](cert_cosmological_collider_identifiability.json): canonical JSON certificate.
