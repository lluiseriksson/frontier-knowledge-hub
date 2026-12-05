# Cohomological Dimension of Henselian Valued Fields with Dense Value Group (arXiv:2610.37961)

- **Authors:** Diego Izquierdo, Giancarlo Lucchini Arteche, Gonzalo Manzano Flores
- **Core Results:**
  - **Dense-Value-Group Kato Filtration (`Theorem isom Kato`):** For any rank-one Henselian mixed-characteristic `(0, p)` field `(K, v)` with value group `Gamma` dense in `R` and residue field `k`, computes every graded piece `rho_q^gamma` of `u_q^gamma(K) / u_q^{>gamma}(K)` up to `e = p*v(p)/(p - 1)` in terms of exterior powers of `Gamma / p*Gamma` and differentials `Omega_k^•, H_p^•(k)` without needing Cohen rings.
  - **Invisible Terms Vanishing (`Theorem th invisible terms`):** Over Kaplansky-maximal (maximally complete) fields, transfinite pseudo-Cauchy sequences eliminate elements accumulating at limit levels of `Gamma cap [0, e]`.
  - **Kato `p`-Dimension Formula (`Theorem thm cd`):** Establishes `dim_p(K) >= dim_{F_p}(Gamma / p*Gamma) + dim_p(k)` unconditionally, with exact equality for maximally complete fields (contrasting non-maximal `Q_p(mu_{p^infty})` where `0 + 0 < 1`).
- **Verification:** `verify_henselian_dense_valued_cohomological_dim.py` + `HenselianDenseValuedCohomologicalDim.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
