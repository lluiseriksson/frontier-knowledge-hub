# Sweep #624 — Higher Du Bois Singularities for Determinantal Varieties: Constructive Lean 4 Dimension-Codimension Partition, Kempf-Lascoux Small Resolution & Eagon-Northcott Non-LCI Barrier (`arXiv:2612.02858`)

- **Date (UTC):** 2026-12-03T03:40:22Z
- **Original author(s):** Hyunsuk Kim, Michael Perlman & Debaditya Raychaudhury ([arXiv:2612.02858](https://arxiv.org/abs/2612.02858))
- **Contribution:** `contributions/2026-12-03_determinantal-varieties-du-bois-non-lci-and-small-resolution-lean` (#608)
- **Verification:** Python `0/0/0` (`91cf1cba5dc044d5`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Determinantal Small-Resolution & Exact Non-LCI Barrier (Lean 4 `3/3`, `0 Classical.choice`):** proves `dim D_k + codim D_k = m*n`, Kempf-Lascoux small-resolution matching, `D_1(m,n)` non-LCI iff `m*n > 4`, and `dim D_k >= 8` for `k >= 2`.
  - **285-Variety Exhaustive Determinantal Audit (`0/0/0`):** verifies `mu(I_{k+1}) > codim(D_k)` on every non-hypersurface determinantal variety through `10 x 10`.
