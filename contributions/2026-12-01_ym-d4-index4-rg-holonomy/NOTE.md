# Index-4 Rotated $D_4 \to 2D_4^*$ RG, Diamagnetic Heavy-Matter $V_{\mathrm{ext}}$ Induction, Global All-$\mathrm{SU}(N)$ Morse Classification, and Volume-Uniform Multi-Block Combes–Thomas Cayley–Sylvester Contraction

**Standalone Repository:** [`lluiseriksson/ym-d4-index4-rg-holonomy`](https://github.com/lluiseriksson/ym-d4-index4-rg-holonomy) (commit `ea9c48e`, Tectonic PDF 147.5 KB)  
**Bridges:** `ym-d4-isospectral-vext-rg`, `ym-4d-hypercubic-rg-barriers`, `ym-multiscale-rg-gap`, and `frontier-knowledge-hub` Sweep #47 (`2026-12-01_su2-holonomy-4cycle-defect-and-evgeny-audit`).  
**Verification:** Lean 4.36.0 `20/20` (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`) + AST-pure zero-float $\mathbb{Z}/\mathbb{Q}/\mathbb{Q}[i]$ `8/8` certs (`SHA256-16: 6d42ec945c653885`) + `5/5` adversarial `pytest`.

---

## Verified Theorems

1. **Self-Similar Index-4 Rotated $D_4 \to 2D_4^*$ RG Decimation:**
   - $M = \operatorname{diag}(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix},\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}) \in \mathbb{Z}^{4\times 4}$ ($M^\top M = M^2 = 2I_4$, $\det M = 4$, $M(D_4) = 2D_4^* \cong \sqrt{2}D_4$, quotient $(\mathbb{Z}/2\mathbb{Z})^2$); 4 coset representatives form a regular tetrahedron $K_4$ (4V, 6E, 4T).
   - Balaban inverse-Hessian trace hierarchy: $\operatorname{Tr}(H_{K_4,\mathrm{star}}^{-1}) = \frac{9}{4} < \frac{5}{2} < \operatorname{Tr}(H_{16\text{-cell},\mathrm{sym}}^{-1}) = \frac{205}{24} < \frac{257}{24} < \frac{179}{12}$ ($\lambda_{\min}(H_{K_4,\mathrm{star}}) = 1$, $3.87\times$ above $\mathbb{Z}^4$ $B_2$).
   - Infinite-volume $p=0$ 41-mode integer spectrum $\{4^4, 8^{26}, 12^8, 16^3\}$ ($\operatorname{Tr}(H^{-1}) = \frac{245}{48}$) with uniform BZ gap $\approx 3.5196 > 0$.
   - 1-step Gaussian Bloch Schur-complement RG preserves exact $O(p^2)$ and $O(p^4)$ $\mathrm{SO}(4)$ isotropy with UV-stabilizing sign flip: $L_{\mathrm{eff}}(p) = 24|p|^2 - \frac{31}{2}|p|^4 + O(|p|^6)$, $S_{\mathrm{eff}}(p) = 16(1 + \frac{1}{36}|p|^2)(|p|^2 I_4 - pp^\top) + O(|p|^6)$.
   - All 24 $W(F_4)$ mirrors preserve $2D_4^*$ and bijectively swap 12 Fine Site-RP $\leftrightarrow$ 12 Coarse Link-RP; $b = \sqrt{2}$ yields exact integer 4D MK parameters ($b^2 = b^{d-2} = 2, b^4 = 4$) halving the `[Kadanoff, Migdal]` width ratio from $4$ to $2$.

2. **Diamagnetic All-$k$ Fredholm Bound, Heavy-Matter 24-Mirror-RP $V_{\mathrm{ext}}$ Induction & Sweep #47 Bridge:**
   - Arbitrary-graph all-$k$ diamagnetic positivity $\operatorname{Tr}(A_0^k) - \operatorname{Tr}(A_U^k) = \frac{1}{2}\sum_{w}\|I-W_U(w)\|_{\mathrm{HS}}^2 \ge 0$ gives an unconditional all-coupling 1-loop Fredholm lower bound with zero negative tail error ($k=3$ + $k=4$, $O(M^{-6})$ on $D_4$ vs $O(M^{-8})$ on $\mathbb{Z}^4$).
   - Positive integer bosonic scalar multiplicities $n_m = L_N/(m(N-m)\binom{N}{m}) \in \mathbb{Z}_{>0}$ in $\Lambda^m(U)$ induce $V_{\mathrm{ext}}(W_\triangle)$ at $k=3$ + $V_{\mathrm{ext}}(W_{C_4})$ at $k=4$ + $R_{\ge 5} \ge 0$ with exact 24-mirror $W(F_4)$ reflection positivity.
   - Complete $D_4$ 4-cycle classification (`282/v = 18 + 144 + 48 + 72`, all 4 classes individually $\mathrm{SO}(4)$-isotropic, exact ratio $c_4/c_3 = 96/4 = 24 = d(D_4)$), 4-triangle edge-disjoint partition ($m_e \equiv 1$, $\frac{1}{3}$ frustration gap), and Sweep #47 Fricke–Vogt–Heron diamond bridge.

3. **All-$\mathrm{SU}(N)$ Global Morse Classification of $V_{\mathrm{ext}}$ & Zero-Penalty Bakry–Émery:**
   - Pairwise pure-cosine $t(1-t)$ cancellation + spanning-tree analyticity proves for **all $N \ge 2$** that $I_N$ is the unique local minimum on $\mathrm{SU}(N)$, nontrivial center elements $\zeta_N^k I_N$ are the only local maxima, and every non-center critical point is a true saddle.
   - Exact all-$N$ Dynkin identity $N(N-1)\binom{N-2}{m-1} = m(N-m)\binom{N}{m}$ gives $\sup\|\operatorname{Hess}_{\mathrm{SU}(N)^\ell} V_{\mathrm{ext}}\|_{\mathrm{op}} = \frac{\ell}{N}$ (zero penalty vs Wilson), with exact equal-$g_0^2$ $D_4/\mathbb{Z}^4$ gains of $2.00\times$ (full global Bakry–Émery) and $\frac{9}{4} = 2.25\times$ (off-diagonal Dobrushin).

4. **Volume-Uniform Multi-Block Combes–Thomas Cayley–Sylvester Infinite Basin:**
   - Rosenblum integration in $(\mathcal{B}_\mu, \|\cdot\|_\mu)$ gives $\|\mathcal{L}_0^{-1}B\|_\mu \le \delta_0^{-1}\|B\|_\mu$ (zero decay-rate loss, zero $|\Lambda|$ or $\Lambda_{\mathrm{UV}}$ dependence); rational Cayley–Sylvester contracts iff $m < 1/\sqrt{7}$; constructive infinite-step basin for $r_0 \le \frac{1}{3}$ preserves $\delta_{\mathrm{eff},\infty} > \frac{74}{100}\delta_{\mathrm{eff},0}$ with $\sum_{k\ge 0}\|U_{S_k}-I\|_\mu < \frac{1}{2}$.

## Adversarial Falsifications Caught

- Naive 4-mode $Q_4(p)$ hits $\lambda_{\min}=0$ at $p=(-\pi,0,\pi,\pi)$ (doubler zero of $d_0^{\mathrm{hyd}}$).
- Coarse $2D_4^*$ triangles have zero in-plane fine $D_4$ midpoints (instead 3 common 4D neighbors).
- On-plane coarse links have 6-path midpoints dipping $\pm 1$ across $\Lambda_0$ (216 cases), obstructing naive on-plane RP pushforward.
- Naive single-character Wilson Bessel MK at $b=\sqrt{2}$ has wrong-sign IR-free flow $\beta' = \beta + \frac{1}{4}$ (heat-kernel flow required).

## Epistemic Scope

Does **not** solve the 4D continuum Yang–Mills Millennium Problem; non-perturbative multi-scale weak-coupling control across infinitely many rescaled RG shells as $\beta \to \infty$ in infinite volume remains open.
