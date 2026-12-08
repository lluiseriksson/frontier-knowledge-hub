# 2612.08670 — Maximal Ideals of Affine Vertex Algebras in Type A at All Levels

- **Paper:** Sihai Jin, *Maximal Ideals of Affine Vertex Algebras in Type A at All Levels*, `arXiv:2612.08670`
- **Core Results Formalized & Verified:**
  1. **Complete Classification (`thm:main`, `cor:all-noncritical`)**: For $V^k(\mathfrak{sl}_n)$ ($n \ge 2$, noncritical $k \ne -n$), $N_k = 0$ unless $k + n = p/q \in \mathbb{Q}_{>0}$ with $\gcd(p,q)=1$, $p \ge 2$. Setting $n = m p + r$ ($0 \le r < p$), the minimal affine singular highest-weight generating family $Q_k = N_k / \mathfrak{u}_- N_k$ is completely determined across all pairs $(n,p,q)$, with exact generator count $s(n,p) = \mathbf{1}_{r \le p-2} + \mathbf{1}_{r \ge 2} + 2\mathbf{1}_{r = p-1} \le 3$ for $2 \le p < n$, sharp at $p \ge 3, r = p-1$.
  2. **Beyond Lowest-Degree Counterexamples (`cor:counter`, $\mathfrak{sl}_5, \mathfrak{sl}_8$)**:
     - $\mathfrak{sl}_6$ at $k = -6 + 4/q$: $Q_k \cong E_{2\omega_3}[3q] \oplus E_{3\theta}[6q]$ ($s=2$, proving degree-$3q$ fails to generate the degree-$6q$ summand).
     - $\mathfrak{sl}_8$ at $k = -8 + 3/q$: $Q_k \cong E_{2\theta}[6q] \oplus E_{\omega_1+\omega_2+\omega_5}[7q] \oplus E_{\omega_3+\omega_6+\omega_7}[7q]$ ($s=3$).
     - $\mathfrak{sl}_5$ at $k = -5 + 3/q$: $Q_k \cong E_{2\theta}[4q] \oplus E_{\omega_1+2\omega_2}[4q] \oplus E_{2\omega_3+\omega_4}[4q]$, whose sum is cyclic under $\alpha_1^\vee(0)$ interpolation with eigenvalues $(2,1,0)$.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_affine_type_a_maximal_ideals.py` -> exact rational Kac–Wakimoto level/weight, conformal degree, Vandermonde Cartan interpolation, and generator-count verification (`OVERALL: ALL PASS`).
  - `lean lean/AffineTypeAMaximalIdeals.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
