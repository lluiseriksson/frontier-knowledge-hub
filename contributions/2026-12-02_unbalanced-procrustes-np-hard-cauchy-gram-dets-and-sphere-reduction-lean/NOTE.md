# The Unbalanced Procrustes Problem Is NP-hard (`arXiv:2612.01913`): Constructive Lean 4 Formalization of Cauchy–Gram Strong-Concavity Determinants (`lem:strong_concav`) & Grassmannian-to-Sphere Reduction (`lem:sphereReduction`)

- **Original Paper:** Kevin Shu, *"The Unbalanced Procrustes Problem Is NP-hard"*, [arXiv:2612.01913](https://arxiv.org/abs/2612.01913) (2026).
- **Attribution & Scope:** The NP-hardness proof of the Unbalanced Procrustes Problem (`thm:UPPHard`), the `m = n - 1` Grassmannian-to-sphere reduction (`lem:sphereReduction`), and the $\mu$-strong concavity of $T_c(s)$ via the Cauchy–Gram matrix $G_{ij} = \frac{c_i c_j}{2(c_i + c_j)}$ (`lem:strong_concav`) are due to Kevin Shu (`arXiv:2612.01913`). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the exact $2 \times 2$ and $3 \times 3$ Cauchy–Gram determinant factorizations and positivity proofs, the homogeneous Grassmannian-to-sphere projection identity, and a Stiefel hypercube certificate, paired with a pure-`ℚ` Python Sylvester-criterion verification through $m = 6$ and sign-invariance audit.

## Verified Results

1. **Exact $2 \times 2$ and $3 \times 3$ Cauchy–Gram Determinant Factorizations (`lem:strong_concav`):**
   - `cauchy_gram_2x2_det_identity_and_pos`: proves identically over `Int`:
     $$(c_1+c_2)^2 c_1 c_2 - 4(c_1 c_2)^2 = c_1 c_2 (c_1 - c_2)^2 > 0 \quad (\forall c_1, c_2 > 0,\; c_1 \neq c_2).$$
   - `cauchy_gram_3x3_det_identity_and_pos`: proves the full cleared-denominator $3 \times 3$ Cauchy–Gram determinant factorization $\det(G_3) \cdot 64 (c_1+c_2)^2 (c_1+c_3)^2 (c_2+c_3)^2 = c_1 c_2 c_3 (c_1-c_2)^2 (c_1-c_3)^2 (c_2-c_3)^2 > 0$ for all pairwise distinct $c_1, c_2, c_3 > 0$.
2. **Grassmannian-to-Sphere Projection Identity (`lem:sphereReduction`):**
   - `grassmannian_sphere_projection_identity`: proves over `Int` that for any homogeneous unit vector $y$ ($y_1^2 + y_2^2 + y_3^2 = s^2$), $Z = s^2 I_3 - y y^T$ has $\mathrm{tr}(Z) = 2 s^2$ and $\langle P, Z \rangle = s^2 \mathrm{tr}(P) - y^T P y$.
   - `stiefel_hypercube_n4_m3_cert` (`[propext]` only): verifies the exact scaled rational Stiefel matrix $X_2 \in \mathbb{Z}^{4 \times 3}$ complementing the hypercube point $y = \frac{1}{2}(1,1,1,1)$ (`X2 X2^T = 4 I_4 - J_4`).
3. **Pure-`ℚ` Sylvester Positivity Through $m = 6$ & Sign Invariance (`verify_unbalanced_procrustes_cauchy.py`):**
   - Certifies `18` leading principal minors (`m = 1..6` across `3` families) against the exact closed-form Cauchy–Gram determinant (`det(G_m) > 0`, confirming $\lambda_{\min}(G) > 0$ by Sylvester's criterion) plus `det(G) = 0` on duplicate entries.
   - Verifies exact Stiefel bases for $n = 3, 4$ and full `8`-pattern diagonal sign-change invariance of the penalty Gram spectrum.

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: c22f64ba71c36f93`):**
  ```bash
  python -W error src/verify_unbalanced_procrustes_cauchy.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/UnbalancedProcrustesCauchy.lean
  ```
