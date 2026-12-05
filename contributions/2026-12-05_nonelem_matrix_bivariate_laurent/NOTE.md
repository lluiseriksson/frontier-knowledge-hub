# An Explicit Non-Elementary Matrix over a Bivariate Laurent Polynomial Ring (arXiv:2609.04275)

- **Authors:** Vasiliy Ionin (PDMI Steklov), Artem Semidetnov (Université de Genève)
- **Core Results:**
  - **Negative Answer to `GE_2` Problem at `(n, m) = (2, 0)` (`Theorem thm:main`):** Let `A` be any discrete valuation ring with fraction field `F` and uniformizer `pi` (such as `Q`, `Q_p`, `F_p(t)`, `F_p((t))`). Proves explicitly that the unipotent matrix `M_pi = [[1 - (X-1)(Y-1)/pi, (Y-1)^2/pi], [-(X-1)^2/pi, 1 + (X-1)(Y-1)/pi]]` in `SL_2(F[X^{+-1}, Y^{+-1}])` does NOT lie in `E_2(F[X^{+-1}, Y^{+-1}])`, hence `F[X^{+-1}, Y^{+-1}]` is not a `GE_2`-ring.
  - **Proof Method:** Uses Serre's amalgamated product decomposition on Bruhat-Tits trees together with Abramenko's degree/valuation bounds (`Lemmas 2.6, 3.2(ii)`).
- **Verification:** `verify_nonelem_matrix_bivariate_laurent.py` + `NonelemMatrixBivariateLaurent.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).