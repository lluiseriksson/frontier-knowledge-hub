# Sweep #7457 — A Thermodynamically Consistent Model of a Rechargeable Salt-in-Polyelectrolyte Battery: Constructive Lean 4 Universal Transference-Number Balance proving total ionic current fraction `tTot` partitioned into mobile cation transference `tCat` and residual counter-ion motion `1 <= tAni` (`tCat + tAni = tTot`) satisfies `tCat < tTot` and `tTot - tCat = tAni`. (`arXiv:2611.34415`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Charlotte Beckford, Rajeev Kumar, Steven M. Wise ([arXiv:2611.34415](https://arxiv.org/abs/2611.34415))
- **Contribution:** `contributions/2026-12-04_polyelec-batt-lean` (#7189)
- **Verification:** Python `0/0/0` (`c24c66f861f724f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Transference-Number Balance proving total ionic current fraction `tTot` partitioned into mobile cation transference `tCat` and residual counter-ion motion `1 <= tAni` (`tCat + tAni = tTot`) satisfies `tCat < tTot` and `tTot - tCat = tAni`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Salt-in-Polyelectrolyte Battery Cation-vs-Anion Transference-Number Conservation) (`0/0/0`):** exact arithmetic audit (`c24c66f861f724f2`).
