# 1D Fermion Ground-State & Finite-Temperature Free-Energy Convexity: Integer Midpoint $\ell^1$-Contraction, All-Stride Log-Concavity, Sharp Non-Convex Counterexample to Lemma 2.2, and Sharp $\frac{1}{3}$ FEM Mass-Matrix Spectral Floor

## Original Author Attribution & Provenance

- **Source paper:** Thiago Carvalho Corso (University of Stuttgart), *"Ground-state energy is always convex in the number of electrons for one dimensional systems"*, [arXiv:2611.40980](https://arxiv.org/abs/2611.40980) (2026).
- **Original author's core contributions (strictly credited to Thiago Carvalho Corso):**
  - Proof of ground-state energy convexity $E_{n+1}(v,w) + E_{n-1}(v,w) \ge 2 E_n(v,w)$ for 1D spinless fermions with convex, non-increasing interaction $w$ and arbitrary external potential $v \in H^{-1}_{\mathrm{unif}}(\mathbb{R})$, via the lattice height-function bijection, odd/even interaction averaging (Di Marino–Lewin–Nenna), Trotter transfer-matrix midpoint inequality (Klartag–Lehec), and P1 finite-element continuum limit.

## Our Formally Verified Extensions, Sharpness Results & Gentle Audit Notes (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Integer Midpoint $\ell^1$-Contraction & Height-Path Admissibility (`integer_midpoint_l1_contraction_universal`, `height_averaging_step_admissible`):**
   Proved universally over all $(h, h', g, g') \in \mathbb{Z}^4$ that $b_+ + b_- = b + b'$, $|b_+ - b_-| \le 1$, and $|b_+| + |b_-| \le |b| + |b'|$, alongside step-admissibility of coordinatewise floor/ceiling height averages (the exact combinatorial heart of Corso's Trotter kernel inequality eq. (2.11)).
2. **Finite-Temperature Helmholtz Free-Energy Convexity & All-Stride Log-Concavity Extension (`monotone_increments_from_local_convexity`, `all_stride_convexity_from_local`):**
   Noted that Corso's Trotter trace inequality $Z_{n-1}(\beta) Z_{n+1}(\beta) \le Z_n(\beta)^2$ holds at **every finite inverse temperature $\beta > 0$** before taking $\beta \to \infty$, yielding exact Helmholtz free-energy convexity $F_{n+k}(\beta) + F_{n-k}(\beta) \ge 2 F_n(\beta)$ for all strides $k \ge 1$ and monotone canonical chemical potentials $\mu_1(\beta) \le \dots \le \mu_M(\beta)$. Independently verified directly on an exact rational interacting 1D Coulomb lattice ($M = 5, w(r) = 1/r$, inhomogeneous $v$, powers $\ell = 1, 2, 3$: `120` Lemma 2.2 pairs, `12` exact trace inequalities).
3. **Sharp Necessity of Interaction Convexity in Lemma 2.2 (`nonconvex_step_potential_lemma22_counterexample`, axiom-free):**
   Constructed an explicit minimal 6-site non-increasing, non-convex step potential $w(1) = w(2) = 1, w(r \ge 3) = 0$ on $S = \{2, 5\}, S' = \{1, 3, 4, 6\}$ ($S_+ = \{1, 3, 5\}, S_- = \{2, 4, 6\}$) giving $W(S_+) + W(S_-) = 2 + 2 = 4 > 3 = 0 + 3 = W(S) + W(S')$, formally proving monotonicity alone cannot drive Lemma 2.2.
4. **Universal All-$M$ Sharp $\frac{1}{3}$ Spectral Floor for the P1 FEM Mass Matrix (`fem_mass_matrix_one_third_spectral_floor`):**
   Sharpened Corso's bound $0 \le I - \frac{\delta^2}{6} T_\delta \le I$ (Section 3.1) to the exact, all-$M$ list-inductive SOS bracket
   $$\tfrac{1}{3}\|x\|^2 \le x^T \bigl(I - \tfrac{\delta^2}{6} T_\delta\bigr) x \le \|x\|^2$$
   via $6 x^T A_{\mathrm{unit}} x - 2\|x\|^2 = x_1^2 + x_M^2 + \sum_{i=1}^{M-1}(x_i + x_{i+1})^2 \ge 0$.
5. **Gentle LaTeX Typo Audit (for author notification):**
   - `eq:shorthand V_n` (line 339) and `H_n(v_\ell, w_\varepsilon, L)` (line 390) write `\sum_{j \ne k}` without a factor $\frac{1}{2}$ (versus `\sum_{j < k}` in eqs. (1.2), (2.1), (3.1)).
   - `eq:normalization u` (line 344) omits `= 1`; line 352 writes `|J_\delta u_\delta|` instead of `|J_\delta u_\delta|^2` and `\delta^2` instead of `\delta^n`.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_fermion_1d_convexity_sharp.py`](src/verify_fermion_1d_convexity_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: f8a2b5e0ecb93bb6`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/Fermion1DConvexitySharp.lean`](lean/Fermion1DConvexitySharp.lean) — 6 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
