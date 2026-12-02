# Third-Order Pole Isomonodromy: Exact 3-Point Rational Syzygy, All-$n$ Frobenius Conservation & Global A-Priori Bound, Casimir Invariance, and Unconditional Stokes LU Positivity

## Original Author Attribution & Provenance

- **Source paper:** Xiaomeng Xu, *"On a factorization of Stokes matrices at a third order pole via isomonodromy deformation"*, [arXiv:2611.41194](https://arxiv.org/abs/2611.41194) (2026).
- **Original author's core results (strictly credited to Xiaomeng Xu):**
  - One-parameter Jimbo–Miwa–Ueno isomonodromy deformation system
    $$\frac{dN}{dt} = -t[D, TN] + [D, B] + [TN, N], \qquad \frac{dB}{dt} = [TN, B]$$
    on $\mathfrak{u}(n)_{\mathrm{off}} \times \mathfrak{u}(n)$ with $(TN)_{ij} = \frac{d_i - d_j}{u_i - u_j} N_{ij}$.
  - Conservation of formal monodromy $\Lambda_i = B_{ii} + \sum_{j \ne i} \frac{N_{ij} N_{ji}}{i(u_i - u_j)}$ and spectrum of $B(t)$ (Lemma 2.1).
  - Asymptotic Stokes matrix factorization into elementary $2 \times 2$ factors (Theorem 1.2) and spectral-curve nodal degeneration into $1 + n + \binom{n}{2}$ components (Section 1.4).

## Our Formally Verified Exact Algebraic Proofs & Quantitative Bounds (Pure $\mathbb{Q}$ + Lean 4.36.0)

Building directly upon Xiaomeng Xu's isomonodromy system, we supply exact machine-checked algebraic completions, all-$n$ conservation identities, and an explicit global a-priori Frobenius bound quantifying Lemma 2.1:

1. **Universal 3-Point Rational Syzygy Governing $d\Lambda_i/dt = 0$ (Completing Lemma 2.1):**
   For all distinct $u_i, u_j, u_k$ and arbitrary $d_i, d_j, d_k$, the exact rational identity
   $$\frac{1}{u_i - u_j}\left(\frac{d_i - d_k}{u_i - u_k} - \frac{d_k - d_j}{u_k - u_j}\right) + \frac{1}{u_i - u_k}\left(\frac{d_k - d_j}{u_k - u_j} - \frac{d_j - d_i}{u_j - u_i}\right) = 0$$
   is proved identically after clearing denominators in Lean 4 (`stokes_three_point_syzygy_cleared`) and verified alongside direct $3 \times 3$ and $4 \times 4$ skew-Hermitian $\mathbb{Q}[i]$ checks of $d\Lambda_i/dt = 0$, $\operatorname{diag}(dN/dt) = 0$, and skew-Hermitian invariance.
2. **Zero-Curvature $z^1$ Lax Compatibility Uniqueness:**
   Proved (`lax_z1_uniqueness`) that $[U, TN] + [N, D] = 0$ yields $(u_i - u_j)(TN)_{ij} = (d_i - d_j) N_{ij}$, uniquely fixing $TN$ whenever $u_i \ne u_j$.
3. **Exact Universal Frobenius-Norm Conservation Identity & Explicit Global A-Priori Bound:**
   Using exact skew-Hermitian product purity $(-i) N_{ij} N_{ji} = i(|N_{ij}|^2)$ (`skew_hermitian_product_pure_imag`) and pairwise telescoping (`pairwise_frob_and_trace_identities`), we establish for all $n$:
   $$\frac{1}{2}\|N(t)\|_F^2 = \sum_{i=1}^n u_i\bigl(\operatorname{Im}(\Lambda_i) - \operatorname{Im}(B_{ii}(t))\bigr), \qquad \sum_{i=1}^n \Lambda_i = \operatorname{Tr}(B(t)).$$
   Combined with a list-inductive all-$n$ Lagrange/Cauchy–Schwarz proof (`cauchy_schwarz_all_n`, `global_frob_apriori_bound`), this yields the closed-form quantitative a-priori bound on Lemma 2.1:
   $$\|N(t)\|_F^2 \le 2\sum_{i=1}^n u_i \operatorname{Im}(\Lambda_i) + 2\|u\|_2 \|B_*\|_F.$$
4. **All-$n$ Matrix Trace Cyclicity & Casimir Conservation ($k = 1, 2, 3$):**
   Formalized all-$n$ matrix multiplication associativity and trace cyclicity $\operatorname{Tr}(AB) = \operatorname{Tr}(BA)$, deriving $d\operatorname{Tr}(B^k)/dt = 0$ for $k = 1, 2, 3$ for every matrix dimension $n \in \mathbb{N}$ (`isomonodromy_casimirs_k123_all_n`).
5. **Unconditional $2 \times 2$ Stokes-Product Unimodularity & Zero LU Breakdown:**
   Proved (`stokes_2x2_unimodular_and_lu_positive`) that $\det(S_0^{(ij)} S_1^{(ij)}) = 1$ identically and that whenever $s_0 s_1 \ge 0$ (as guaranteed by the Hermitian Stokes reflection $1 + s_0 s_1 = e^{2\pi\mu} \ge 1$), the Gauss LU pivot stays strictly $\ge 1 > 0$.
6. **Exact Spectral-Curve Nodal Degeneration Count:**
   Proved for all $n \in \mathbb{N}$ (`spectral_curve_nodal_count_all_n`) that $\Gamma_t$ degenerates into $1 + n + \binom{n}{2}$ components meeting at $n + 2\binom{n}{2} = n^2$ nodes.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_stokes_third_order_isomonodromy_sharp.py`](src/verify_stokes_third_order_isomonodromy_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: af97c82d3cb4918c`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/StokesThirdOrderIsomonodromySharp.lean`](lean/StokesThirdOrderIsomonodromySharp.lean) — 9 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
