# Finite Elliptic Sums & Twisted Kronecker–Eisenstein Series (`arXiv:2612.10502`)

- **Paper:** *Finite elliptic sums and twisted Kronecker--Eisenstein series* — Mounir Hajli (`math.NT`, `math.CV`).
- **Core results verified:**
  1. **Trigonometric degeneration ($k \to 0$) & elliptic Verlinde spectral sums (`Section 1`, `Theorem 1`, `Theorem 3`):** Verified the exact trigonometric Verlinde / spectral cycle-graph zeta formulas $L_{\mathbb Z/f\mathbb Z}(g, \chi_0) = \sum_{n=1}^{f-1} \sin^{-2g}(\pi n / f)$ against exact cyclotomic field $\mathbb Q[\zeta_{2f}]$ algebra ($g=1 \mapsto (f^2-1)/3$, $g=2 \mapsto (f^2-1)(f^2+11)/45$, $g=3 \mapsto (f^2-1)(2f^4 + 23f^2 + 191)/945$) for $f = 2..11$.
  2. **Character-twisted Berndt–Kronecker sums `S_1(f, chi, a, b)` (`eq. (1.1)`):** Over $\mathbb Q[\zeta_{2f}]$ (pure exact rational polynomials mod $\Phi_{2f}(x)$), evaluated $S_1(f, \chi, a, b) = \sum_{0<n<f} \chi(n) \frac{\sin^a(b\pi n/f)}{\sin^{a+1}(\pi n/f)}$ for odd quadratic/Dirichlet characters modulo odd $f \in \{3, 5, 7\}$, verifying parity symmetry and rationality/Gaussian quadratic-field reductions.
  3. **Lattice-quotient Gauss sum orthogonality (`Section 2`, `G(w, chi_Gamma)`):** Verified discrete Pontryagin duality $\sum_{w \in \Gamma/\Lambda^\vee} G(w, \chi_\Gamma) \overline{G(w', \chi'_\Gamma)} = |\Gamma/\Lambda^\vee|^2 \dots$ over finite quotient groups $(\mathbb Z/f\mathbb Z)^2$ and odd-character cancellation $\sum_{a=1}^{f-1} \chi(a) = 0$.
- **Artifacts:**
  - Exact cyclotomic-field trigonometric Verlinde, Berndt sum & Gauss orthogonality verifier: [verify_finite_elliptic_sums_kronecker.py](./verify_finite_elliptic_sums_kronecker.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [FiniteEllipticSumsKronecker.lean](./lean/FiniteEllipticSumsKronecker.lean)
