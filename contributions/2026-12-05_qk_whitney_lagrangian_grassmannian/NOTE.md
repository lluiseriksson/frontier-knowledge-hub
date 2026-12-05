# Quantum K-Theoretic Whitney Relation for Lagrangian Grassmannian (arXiv:2611.21654)

- **Author:** Takafumi Kouno (Waseda University)
- **Core Results:**
  - **Quantum `K`-Whitney Relation (`Theorem thm:Whitney_rel`):** Proves the physics conjecture of Gu-Mihalcea-Sharpe-Zou (`[GMSZ (6.95)]`) in `QK_T(LG(n))[y]`:
    `lambda_y(S) * lambda_y(Q) = lambda_y(C^{2n}) - y^2 Q sum_{d=0}^{2n-2} y^d F_d`, where `F_d = sum_k [extprod^{d-2k} Q]` for `0 <= d <= n-1` and reflects symmetrically `F_d = F_{2n-2-d}` for `n <= d <= 2n-2`.
  - **Ring Presentation (`Theorem thm:Whitney_presentation`):** Uses Kato's pushforward `QK_T(Sp_{2n}/B) ->> QK_T(LG(n))`, quantum alcove Chevalley formulas, and the Nakayama-type argument to prove `QK_T(LG(n)) ~ (R(T)[[Q]])[x_1..x_n, y_1..y_n]^{S_n} / J_{LG(n)}`.
- **Verification:** `verify_qk_whitney_lagrangian_grassmannian.py` + `QkWhitneyLagrangianGrassmannian.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
