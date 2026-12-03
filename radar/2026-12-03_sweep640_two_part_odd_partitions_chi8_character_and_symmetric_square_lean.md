# Sweep #640 — Two-Part Odd-Multiplicity Partitions: Constructive Lean 4 Exact chi_8 = (-2/.) Character Equivalence, Symmetric-Square Decomposition & Period-4 Sign Flip (`arXiv:2612.02696`)

- **Date (UTC):** 2026-12-03T04:38:57Z
- **Original author(s):** Kilian Rausch & Johann Stumpenhusen ([arXiv:2612.02696](https://arxiv.org/abs/2612.02696))
- **Contribution:** `contributions/2026-12-03_two-part-odd-partitions-chi8-character-and-symmetric-square-lean` (#624)
- **Verification:** Python `0/0/0` (`42065276ac07232b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact `chi_8` Character Equivalence & Symmetric-Square Identity (Lean 4 `3/3`, `0 Classical.choice`):** proves `(-1)^{floor(r/2)} = chi_8(2r+1)`, universal `2*pairSum + sqSum = (sum)^2`, and period-4/half-flip laws.
  - **Degree-60 Lacunary Theta & Two-Part Partition Audit (`0/0/0`):** verifies `2*S(q) = F(q)^2 - G(q)` and `1 + 2*F(q) = theta(q)*theta(q^2)` identically through `q^{60}`.
