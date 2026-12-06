# Unitriangular Factorization of Holomorphic Symplectic Matrices (`arXiv:2507.18963`, Cycle #1079)

- **Paper:** *Unitriangular factorization of holomorphic symplectic matrices*, Gaofeng Huang, Frank Kutzschebauch, and Phan Quoc Bao Tran (`arXiv:2507.18963`).
- **Core Results:**
  1. **Skew-Diagonal Gromov–Vaserstein Theorem (Thm. 1):** Every null-homotopic holomorphic map $f: X \to \mathrm{Sp}_{2n}(\mathbb{C})$ from a finite-dimensional reduced Stein space $X$ factors into $K(n, d)$ elementary unitriangular matrices $M^\pm(A_k, Z_k)$ with respect to $\tilde{\Omega} = \left[\begin{smallmatrix} 0 & L_n \\ -L_n & 0 \end{smallmatrix}\right]$ by collapsing $2n$ fiber equations into one equation for stratified Oka-ellipticity.
  2. **Solution of HKS Open Problem (Thm. 2):** Every unitriangular $\tilde{\Omega}$-symplectic matrix decomposes into at most $7$ (and at most $4$ when $n \in \{2, 3\}$) unitriangular $\Omega$-symplectic matrices, yielding
     $$6 \le K_{\mathrm{symp}}(n,d) \le 7 \tilde{K}_{\mathrm{symp}}(n,d) \quad (n \ge 4), \qquad K_{\mathrm{symp}}(n,d) \le 4 \tilde{K}_{\mathrm{symp}}(n,d) \quad (n=2,3).$$
  3. **Explicit Low-Dimensional Stein Bounds (Prop. 1):** $5 \le K_{\mathrm{symp}}(n,1) \le 16$ ($n=2,3$), $\le 28$ ($n \ge 4$), and $5 \le K_{\mathrm{symp}}(n,2) \le 20$ ($n=2,3$), $\le 35$ ($n \ge 4$).
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_huang_kutzschebauch_tran_symplectic_unitriangular.py`) + 20-theorem constructive Lean 4.36.0 proof (`HuangKutzschebauchTranSymplecticUnitriangular.lean`, `0 Classical.choice`, `0 sorry`).
