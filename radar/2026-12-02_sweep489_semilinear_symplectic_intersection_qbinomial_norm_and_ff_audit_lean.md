# Sweep #489 — Semilinear Symplectic Intersection Distributions: Constructive q-Binomial Theorem, All-Rank Normalization (H Odd/Even) in Lean 4 & Exact Finite-Field Lagrangian Audits (`arXiv:2612.01516`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Tomoya Hayata & Takahiro Tsushima ([arXiv:2612.01516](https://arxiv.org/abs/2612.01516))
- **Contribution:** `contributions/2026-12-02_semilinear-symplectic-intersection-qbinomial-norm-and-ff-audit-lean` (#472)
- **Verification:** Python `0/0/0` (`b2d951895cd21f25`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive `q`-Binomial Theorem & Exact All-Rank Normalization (Lean 4 `4/4`, `0 Classical.choice`):** proves the full `q`-binomial theorem over `Int` and exact normalization `sum M_i = prod_{k=1}^r (Q^k + 1)` for BOTH `H` odd and `H` even plus `g:eq:transverse` parity gap.
  - **7 First-Principles Finite-Field Lagrangian Enumerations (`0/0/0`):** verifies exact empirical `M_i(T)` for irreducible Frobenius-semilinear symplectic maps over `F_2, F_3, F_4, F_8, F_9` (`r = 1, 2`, `H` odd & even) plus `42` symbolic `(r, Q)` pairs.
