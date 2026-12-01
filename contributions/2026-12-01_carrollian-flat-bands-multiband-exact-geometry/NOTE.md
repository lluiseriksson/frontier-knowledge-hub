# Multi-Band Carrollian Flat-Band Classification, Exact All-$\tau$ Cross-Stitch Quantum Metrics, Constant-Metric Geodesic-Curvature Obstructions, and 2D Clifford-Nilpotent Supertranslation Non-Closure

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (note) / MIT (verifier & Lean 4.36.0 kernel)
- **Target Paper:** Satoshi Iso, Puttarak Jai-akson, & Tomoki Ozawa, *Carrollian Flat Bands: Quantum Geometry and a Hierarchy of Immobility*, `arXiv:2611.37069v1` (`cond-mat.mes-hall`, Nov 2026).
- **Companion Verification:**
  - Pure-stdlib exact-$\mathbb{Q}/\mathbb{Q}(i,\sqrt{2})$ verifier (`python -W error`, `AST_AUDIT: float_consts=0 float_calls=0 div_ops=0`, `SHA256-16: cb328494c963ba32`, `OVERALL: ALL PASS`): [`src/verify_carrollian_flat_bands.py`](src/verify_carrollian_flat_bands.py)
  - Zero-dependency Lean 4.36.0 kernel (`-DwarningAsError=true`, **13/13 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/CarrollianFlatBands.lean`](lean/CarrollianFlatBands.lean)

---

## Executive Summary

Iso, Jai-akson, and Ozawa (`arXiv:2611.37069v1`) establish an elegant geometric hierarchy for an **isolated nondegenerate ($N_b = 1$) flat band**:
$$\text{Ultra-local Carrollian } ([\bar{n}_{\mathbf{q}}, \bar{n}_{\mathbf{q}'}] = 0) \;\Longleftrightarrow\; g_{ij}^{\min}(\mathbf{k}) = 0 \;\Longleftrightarrow\; \text{monomial (disjoint-support CLSs)} \;\Longrightarrow\; \text{Carrollian } (\Omega_{ij}(\mathbf{k}) = 0).$$
They illustrate this on 1D/2D extended cross-stitch lattices to leading order $O(\tau^2)$, analyze interaction-induced motion via $\mathcal{D}_{k_i}\Lambda_{\mathbf{k}+\mathbf{q}, \mathbf{k}} = -\frac{1}{2}q_a q_b \partial_{k_i} g_{ab}(\mathbf{k}) + O(q^3)$, and discuss finite-range microscopic supertranslation conservation vs. closure in Supplemental Material Sec. II.

We prove **four sharp, exact, non-perturbative theorems** that resolve the multi-band ($N_b \ge 2$) generalization, upgrade the cross-stitch quantum metrics to exact all-$\tau$ closed forms, uncover the higher-order geodesic-curvature obstruction when $\partial_k g \equiv 0$, and construct the minimal 2D nearest-neighbor witness for SM Sec. I–II:

1. **Theorem 1 (Complete Multi-Band $N_b \ge 1$ Classification & Exact Breakdown of BOTH $g^{\min} = 0 \implies$ Ultra-Local AND $g^{\min} = 0 \implies$ Carrollian for $N_b \ge 2$):**
   For any rank-$N_b$ orthogonal projector $P_0$ on $\mathbb{C}^M$ and site projectors $E_a = |a\rangle\langle a|$, we prove the exact one-line Cauchy–Schwarz commutator identity
   $$\|[P_0 E_a P_0, P_0 E_b P_0]\|_F^2 = 2 |(P_0)_{ab}|^2 \Big((P_0)_{aa}(P_0)_{bb} - |(P_0)_{ab}|^2\Big) \qquad (\forall\, a \neq b).$$
   Hence a rank-$N_b$ flat band is ultra-local Carrollian **if and only if** $g^{\min}_{ij}(\mathbf{k}) \equiv 0$ **AND** $[P_0 E_{\mathbf{x}} P_0, P_0 E_{\mathbf{y}} P_0] = 0$ for all physical site clusters $\mathbf{x}, \mathbf{y}$ (equivalently, after site-local unitaries, $P(\mathbf{k}) = \bigoplus_{\alpha=1}^{N_b} P^{(\alpha)}(\mathbf{k})$ decomposes into $N_b$ rank-1 monomial bands with mutually disjoint orbital supports).
   For **$N_b = 2$**, BOTH single-band implications fail strictly on the minimal 3-orbital on-cell molecular projector $P_0 = I_3 - \frac{1}{3}\mathbf{1}\mathbf{1}^T$ (**zero hopping, $g^{\min} \equiv 0$, $\operatorname{tr}\mathcal{F}_{xy} \equiv 0$**):
   - **1D** ($\delta_a = a/3$): $g^{\min} \equiv 0$ and $\mathcal{F} \equiv 0$, **yet** $\|[\bar{N}_a, \bar{N}_b]\|_F^2 = \frac{2}{27} > 0$ ($\|[\bar{N}_a, \bar{N}_b]\|_{\mathrm{op}} = \frac{\sqrt{3}}{9} > 0$) — **NOT ultra-local**!
   - **2D** ($\boldsymbol{\delta}_1=(0,0), \boldsymbol{\delta}_2=(1/3,0), \boldsymbol{\delta}_3=(0,1/3)$): $g^{\min} \equiv 0$ and $\operatorname{tr}\mathcal{F}_{xy} \equiv 0$, **yet** the non-Abelian Berry curvature $\mathcal{F}_{xy} = i[P_0 \hat{x} P_0, P_0 \hat{y} P_0]$ satisfies $\mathcal{F}_{xy}^2 = \frac{1}{2187}P_0$ (eigenvalues $\pm\frac{\sqrt{3}}{81} \neq 0$), so $[\bar{B}_x, \bar{B}_y] \neq 0$ — **$g^{\min} = 0$ does NOT even imply Carrollian for $N_b \ge 2$**!

2. **Theorem 2 (Exact All-$\tau$ Non-Perturbative Minimal Quantum Metric for Both Cross-Stitch Models & Exact All-$\tau$ Embedding Optimality):**
   - For **every** inversion-even real 2-orbital flat band ($|u_{-\mathbf{k}}\rangle = |u_{\mathbf{k}}\rangle \in \mathbb{R}^2$), the linear shift cross-term under any $(U, \boldsymbol{\Delta}) \in U(2) \times \mathbb{R}^d$ is inversion-odd and integrates to zero identically, proving $\boldsymbol{\Delta}_{\mathrm{opt}} = \mathbf{0}$ **for all $\tau \in \mathbb{R}$** (upgrading the paper's $O(\tau^2)$ check).
   - **Exact 1D all-$\tau$ closed form:**
     $$\langle g^{\min}_{\mathrm{1D}}\rangle(\tau) = \frac{1}{2}\!\left(v(\tau) - \frac{u(\tau) + v(\tau)}{2\sqrt{4\tau^4 + 1}}\right), \qquad u = \sqrt{\sqrt{4\tau^4+1} - 2\tau^2},\quad v = \sqrt{\sqrt{4\tau^4+1} + 2\tau^2},$$
     with exact Catalan-number Taylor expansion $\langle g^{\min}_{\mathrm{1D}}\rangle(\tau) = \sum_{m=0}^\infty \frac{1}{2} c_{2m} C_m \tau^{2m+2} = \frac{1}{2}\tau^2 + \tau^4 - \frac{1}{4}\tau^6 - \frac{5}{2}\tau^8 + \frac{7}{16}\tau^{10} + \frac{63}{8}\tau^{12} + \cdots$ (zero odd powers of $\tau$, exact linear large-$\tau$ asymptotics $\tau - \frac{1}{4\tau} + O(\tau^{-3})$).
   - **Exact 2D triangular rational expansion through $O(\tau^{10})$:**
     $$\langle \operatorname{tr} g^{\min}_{\mathrm{tri}}\rangle(\tau) = \frac{3}{2}\tau^2 - 3\tau^3 + 15\tau^4 - \frac{45}{2}\tau^5 - \frac{51}{2}\tau^6 + 420\tau^7 - \frac{3915}{2}\tau^8 + \frac{18165}{4}\tau^9 + \frac{44121}{16}\tau^{10} + O(\tau^{11}),$$
     revealing the large negative cubic correction $-3\tau^3$ driven by odd triangular 3-step loops ($\langle F^3 \rangle = 12 \neq 0$).

3. **Theorem 3 (Constant-Metric Non-Ultra-Local Carrollian Flat Bands & Exact $O(q^4)$ Geodesic-Curvature Obstruction):**
   When $\Omega_{ij} \equiv 0$ AND the quantum metric is identically constant ($\partial_k g(k) \equiv 0$, so the leading $O(q^2)$ gradient term in Eq. (17) vanishes identically!), ultra-locality can still fail at $O(q^4)$. For any 2-band Bloch-sphere curve $\mathbf{n}(k) \in S^2$ with constant speed $\|\mathbf{n}'(k)\|^2 = 4g_0 > 0$, Lagrange's 3D identity yields
   $$|\Lambda_{k+q, k}|^2 = 1 - g_0 q^2 + \frac{1}{3}g_0^2\big(1 + \kappa_g(k)^2\big) q^4 + O(q^5),$$
   so $|\Lambda_{k+q, k}|^2$ is $k$-independent iff the **geodesic curvature** $\kappa_g(k)$ is constant iff $\mathbf{n}(k)$ is a circle on $S^2$ iff $g^{\min} = 0$. The real-analytic constant-speed curve $\theta(k) = \frac{\pi}{2} + \beta\sin k$ ($0 < \beta < \pi/2$) satisfies $\kappa_g(0) = 0 \neq \frac{\beta - c\tan\beta}{c} = \kappa_g(\pi/2) < 0$ (certified via $\tan(1/2) > 184/337 > 1/2$), yielding a Carrollian flat band with $\Omega \equiv 0$, $\partial_k g \equiv 0$, yet $g^{\min} > 0$ and $[\bar{n}_q, \bar{n}_{q'}] \neq 0$ at $O(q^4)$.

4. **Theorem 4 (Minimal 4-Orbital 2D Nearest-Neighbor Clifford-Nilpotent Model — Simultaneous Witness for SM Sec. I & Sec. II):**
   The nearest-neighbor 2D tight-binding Hamiltonian $H(\mathbf{k}) = e^{-ik_x} T_x + e^{ik_x} T_x^\dagger + e^{-ik_y} T_y + e^{ik_y} T_y^\dagger$ with $T_x = \sigma_+ \otimes I_2$, $T_y = \sigma_z \otimes \sigma_+$ satisfies:
   - $T_x^2 = T_y^2 = \{T_x, T_y\} = \{T_x, T_y^\dagger\} = 0$ and $H(\mathbf{k})^2 \equiv 2I_4$ (all bands exactly flat at $E = \pm\sqrt{2}$);
   - $[H, Q_f] = \frac{1}{2}[H^2, F] \equiv 0$ for **every** spatial function $f(\mathbf{x})$ (all candidate supertranslations strictly conserved);
   - **Exact plaquette non-closure:** $([Q_f, Q_g])_{\mathbf{x}+\hat{x}+\hat{y},\, \mathbf{x}} = -\frac{1}{4}\big[(f_{00}-f_{11})(g_{01}-g_{10}) - (g_{00}-g_{11})(f_{01}-f_{10})\big] T_x T_y$, giving $([B_x, B_y])_{\mathbf{x}+\hat{x}+\hat{y}, \mathbf{x}} = +\frac{1}{2} T_x T_y \neq 0$ even for global Carroll boosts;
   - **Simultaneous zero minimal metric & uniform-spectrum non-Abelian Berry curvature:** Shifting orbitals to $\boldsymbol{\Delta} = \{(0,0),(0,1),(1,0),(1,1)\}$ makes $D^\dagger(\mathbf{k}) H(\mathbf{k}) D(\mathbf{k}) \equiv H_0$ constant ($g^{\min}_{ij}(\mathbf{k}) \equiv 0$), the physical metric is constant $\operatorname{tr} g(\mathbf{k}) \equiv \frac{1}{2}$, the Chern number is zero ($\operatorname{tr}\mathcal{F}_{xy}(\mathbf{k}) \equiv 0$, consistent with Chen et al. 2014), **yet $\mathcal{F}_{xy}(\mathbf{k})^2 \equiv \frac{1}{16}P(\mathbf{k})$ identically for all $\mathbf{k} \in \mathbb{T}^2$** (uniform nonzero eigenvalues $\pm\frac{1}{4}$ everywhere in the BZ!).

---

## 1. Proof of Theorem 1: Multi-Band Cauchy–Schwarz Criterion & $N_b = 2$ Counterexamples

Let $P_0^2 = P_0 = P_0^\dagger$ be any rank-$N_b$ orthogonal projector on $\mathbb{C}^M$, and let $|p_a\rangle = P_0 |a\rangle$ for $a \in \{1,\dots,M\}$, so $\langle p_a | p_b \rangle = (P_0)_{ab}$ and $\bar{N}_a = P_0 E_a P_0 = |p_a\rangle\langle p_a|$. For $a \neq b$,
$$C_{ab} \equiv [\bar{N}_a, \bar{N}_b] = (P_0)_{ab}\, |p_a\rangle\langle p_b| - (P_0)_{ba}\, |p_b\rangle\langle p_a|.$$
Computing $\operatorname{tr}(C_{ab}^\dagger C_{ab})$ directly gives:
$$\|C_{ab}\|_F^2 = |(P_0)_{ab}|^2 \|p_a\|^2 \|p_b\|^2 + |(P_0)_{ba}|^2 \|p_b\|^2 \|p_a\|^2 - (P_0)_{ab}^2 \langle p_a|p_b\rangle^* \langle p_b|p_a\rangle^* - (P_0)_{ba}^2 \langle p_b|p_a\rangle^* \langle p_a|p_b\rangle^*$$
$$= 2 |(P_0)_{ab}|^2 \Big((P_0)_{aa}(P_0)_{bb} - |(P_0)_{ab}|^2\Big).$$
By Cauchy–Schwarz, $(P_0)_{aa}(P_0)_{bb} - |(P_0)_{ab}|^2 \ge 0$ with equality iff $|p_a\rangle$ and $|p_b\rangle$ are linearly dependent. Therefore, $C_{ab} = 0$ for all $a, b$ iff every pair $\{|p_a\rangle, |p_b\rangle\}$ is either orthogonal or parallel, which partitions the active orbitals into $N_b$ disjoint equivalence classes $S_1 \sqcup \dots \sqcup S_{N_b}$ and forces $P_0 = \bigoplus_{\alpha=1}^{N_b} |v_\alpha\rangle\langle v_\alpha|$ with disjoint supports!

For $N_b = 2$, $M = 3$, and $P_0 = I_3 - \frac{1}{3}\mathbf{1}\mathbf{1}^T$: $(P_0)_{aa} = \frac{2}{3}$, $(P_0)_{ab} = -\frac{1}{3}$ ($a \neq b$), so $\|C_{ab}\|_F^2 = 2\cdot\frac{1}{9}\cdot(\frac{4}{9} - \frac{1}{9}) = \frac{2}{27} > 0$ and $C_{ab}^2 = -\frac{1}{27}P_0$ (proved in Lean: `p0_rank2_idempotent_and_trace`, `nb2_1d_zero_metric_non_ultralocal`, `nb2_2d_zero_metric_non_carrollian`). In 2D with $\boldsymbol{\delta}_1=(0,0), \boldsymbol{\delta}_2=(1/3,0), \boldsymbol{\delta}_3=(0,1/3)$, the Bloch projector $P(\mathbf{k}) = D_{\mathbf{k}} P_0 D_{\mathbf{k}}^\dagger$ has $g^{\min} \equiv 0$, $\operatorname{tr}\mathcal{F}_{xy} \equiv 0$, yet $\mathcal{F}_{xy} = i[P_0 \hat{x} P_0, P_0 \hat{y} P_0] = \frac{i}{9}[\bar{N}_2, \bar{N}_3]$ satisfies $\mathcal{F}_{xy}^2 = \frac{1}{81}\cdot\frac{1}{27}P_0 = \frac{1}{2187}P_0 \neq 0$ (eigenvalues $\pm \frac{\sqrt{3}}{81}$).

---

## 2. Proof of Theorem 2: Exact All-$\tau$ Cross-Stitch Minimal Quantum Metrics

1. **All-$\tau$ Embedding Optimality:** For any real inversion-even 2-orbital Bloch state $|u_{\mathbf{k}}\rangle = |u_{-\mathbf{k}}\rangle \in \mathbb{R}^2$, any $U \in U(2)$ leaves $g_{ij}(\mathbf{k})$ invariant, and shifting orbital 2 by $\boldsymbol{\Delta}$ transforms $\langle \operatorname{tr} g'(\mathbf{k})\rangle = \langle \operatorname{tr} g(\mathbf{k})\rangle + |\boldsymbol{\Delta}|^2 \langle p_2(1-p_2)\rangle - 2\boldsymbol{\Delta}\cdot\langle \operatorname{Im}\langle U u_{\mathbf{k}} | n_2 \nabla_{\mathbf{k}}(U u_{\mathbf{k}})\rangle\rangle$. Because $\nabla_{\mathbf{k}}(U u_{\mathbf{k}})$ is inversion-odd while $U u_{\mathbf{k}}$ is inversion-even, the linear cross-term is strictly inversion-odd and averages to zero over the BZ for ALL $\tau \in \mathbb{R}$ (`inversion_odd_cross_term_zero_and_shift_nonneg`).
2. **Exact 1D Closed Form:** In 1D, $F(k) = 2\cos k$ and $g(k) = \frac{(f'(k))^2}{(1 + f(k)^2)^2}$ with $f(k) = 1 + 2\tau\cos k$. Using the partial fraction $\frac{1}{(1+f^2)^2} = \frac{1}{2}\operatorname{Re}\!\left(-\frac{1}{(f - i)^2} - \frac{i}{f - i}\right)$ and the elementary Poisson integrals
   $$J_1(a) = \frac{1}{2\pi}\int_0^{2\pi} \frac{(b\sin k)^2}{a + b\cos k}\,dk = a - \sqrt{a^2 - b^2}, \qquad J_2(a) = -J_1'(a) = \frac{a}{\sqrt{a^2 - b^2}} - 1$$
   at $a = 1 - i$, $b = 2\tau$ ($a^2 - b^2 = -4\tau^2 - 2i = (u - i v)^2$ with $u = \sqrt{\sqrt{4\tau^4+1}-2\tau^2}$, $v = \sqrt{\sqrt{4\tau^4+1}+2\tau^2}$, $uv = 1$) gives
   $$\langle g^{\min}_{\mathrm{1D}}\rangle(\tau) = \frac{1}{2}\operatorname{Re}\!\left(-i - \frac{1-i}{u-iv} + i(u-iv)\right) = \frac{1}{2}\left(v - \frac{u+v}{2\sqrt{4\tau^4+1}}\right).$$
   Its Taylor series comes from $\langle (4\sin^2 k)(2\cos k)^{2m} \rangle = 2\binom{2m}{m} - 2\binom{2m}{m-1} = 2 C_m$ (Catalan numbers!) multiplied by $\frac{1}{4}[x^{2m}](1 + x + x^2/2)^{-2}$, satisfying the exact algebraic equation $\big(16(4t^2+1)G^2 - (32t^3 - 16t^2 + 8t - 2)\big)^2 = (16t^2 - 8t + 2)^2(4t^2 + 1)$ ($t = \tau^2$, proved in Lean `cross_stitch_1d_radical_reduction` and verified to degree $\tau^{28}$ in exact $\mathbb{Q}[[t]]$).
3. **Exact 2D Triangular Series:** Expanding $\frac{\tau^2}{4}|\nabla F|^2(1 + \tau F + \frac{1}{2}\tau^2 F^2)^{-2}$ via exact Laurent-polynomial moments in $\mathbb{Q}[z_1^{\pm 1}, z_2^{\pm 1}]$ yields the exact rational series through $\tau^{10}$ (notably the non-zero $-3\tau^3$ cubic correction).

---

## 3. Proof of Theorems 3 & 4: Geodesic-Curvature Obstruction & 2D Clifford-Nilpotent Model

- **Theorem 3:** On $S^2$, differentiating $\mathbf{n}\cdot\mathbf{n} = 1$ and $\|\mathbf{n}'\|^2 = w^2 = 4g_0$ (constant) gives $\mathbf{n}\cdot\mathbf{n}' = 0$, $\mathbf{n}\cdot\mathbf{n}'' = -w^2$, $\mathbf{n}'\cdot\mathbf{n}'' = 0$, $\mathbf{n}\cdot\mathbf{n}''' = 0$, and $\mathbf{n}\cdot\mathbf{n}^{(4)} = \|\mathbf{n}''\|^2$. By Lagrange's 3D identity (`lagrange_3d_geodesic_identity` in Lean), $w^2\|\mathbf{n}''\|^2 = w^6 + \det(\mathbf{n},\mathbf{n}',\mathbf{n}'')^2 = w^6(1 + \kappa_g^2)$, yielding $|\Lambda_{k+q, k}|^2 = \frac{1}{2}(1 + \mathbf{n}(k+q)\cdot\mathbf{n}(k)) = 1 - g_0 q^2 + \frac{1}{3}g_0^2(1 + \kappa_g(k)^2) q^4 + O(q^5)$.
- **Theorem 4:** Direct 4×4 matrix multiplication (`clifford_nilpotent_2d_exact`), 2-step plaquette algebra (`plaquette_supertranslation_commutator`), and exact symbolic $\mathbb{Q}(i,\sqrt{2})[z_x^{\pm 1}, z_y^{\pm 1}]$ arithmetic (`clifford_2d_fxy_sq_eq_one_sixteenth_p0` + full-torus verification in Python) prove simultaneously $H(\mathbf{k})^2 \equiv 2I_4$, $[H, Q_f] \equiv 0$, $([B_x, B_y])_{\mathbf{x}+\hat{x}+\hat{y}, \mathbf{x}} = \frac{1}{2}T_x T_y \neq 0$, $g^{\min} \equiv 0$, $\operatorname{tr} g(\mathbf{k}) \equiv \frac{1}{2}$, $\operatorname{tr}\mathcal{F}_{xy}(\mathbf{k}) \equiv 0$, and $\mathcal{F}_{xy}(\mathbf{k})^2 \equiv \frac{1}{16} P(\mathbf{k})$ for all $(k_x, k_y) \in \mathbb{T}^2$.

---

## 4. Verification Summary

| Component | Command | Result |
|---|---|---|
| Pure-stdlib exact-$\mathbb{Q}/\mathbb{Q}(i,\sqrt{2})$ Python verifier | `python -W error contributions/2026-12-01_carrollian-flat-bands-multiband-exact-geometry/src/verify_carrollian_flat_bands.py` | **EXIT 0**, `AST_AUDIT: float_consts=0 float_calls=0 div_ops=0`, `SHA256-16: cb328494c963ba32`, **`OVERALL: ALL PASS`** |
| Zero-dependency Lean 4.36.0 kernel | `lean -DwarningAsError=true contributions/2026-12-01_carrollian-flat-bands-multiband-exact-geometry/lean/CarrollianFlatBands.lean` | **EXIT 0**, **13/13 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
