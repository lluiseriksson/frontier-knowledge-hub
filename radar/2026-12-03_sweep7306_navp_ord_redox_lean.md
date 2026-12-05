# Sweep #7306 — Na/Vacancy Ordering and Its Interplay with Phase Stability, Redox Chemistry, and Local Structure in Na$_x$V$_2$(PO$_4$)$_3$: Constructive Lean 4 Universal Na/Vacancy Sublattice Conservation proving total crystallographic Na sites `sTot` partitioned into occupied Na+ ions `sNa` and ordered vacancies `1 <= sVac` (`sNa + sVac = sTot`) satisfies `sNa < sTot` and `sTot - sNa = sVac`. (`arXiv:2611.37776`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Stefan Schären, Manuel Dillenz, Valentina Sanella et al. ([arXiv:2611.37776](https://arxiv.org/abs/2611.37776))
- **Contribution:** `contributions/2026-12-04_navp-ord-redox-lean` (#7044)
- **Verification:** Python `0/0/0` (`6a7b455a0fb84d52`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Na/Vacancy Sublattice Conservation proving total crystallographic Na sites `sTot` partitioned into occupied Na+ ions `sNa` and ordered vacancies `1 <= sVac` (`sNa + sVac = sTot`) satisfies `sNa < sTot` and `sTot - sNa = sVac`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NASICON Na_xV_2(PO_4)_3 Sodium-Site Occupation vs Vacancy Conservation) (`0/0/0`):** exact arithmetic audit (`6a7b455a0fb84d52`).
