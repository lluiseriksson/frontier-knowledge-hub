# Sweep #5789 — Optimality of Affine Policies in Distributionally Robust Constrained Linear Control: Constructive Lean 4 Universal DRO Conservatism Telescoping proving nominal, affine-DRO, and worst-case control costs `cNom <= cAff <= cWorst` satisfy `cNom <= cWorst` with exact additive conservatism split `(cAff - cNom) + (cWorst - cAff) = cWorst - cNom` (`arXiv:2612.05120`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Karthyek Murthy, Divya Padmanabhan ([arXiv:2612.05120](https://arxiv.org/abs/2612.05120))
- **Contribution:** `contributions/2026-12-04_dro-affine-ctrl-lean` (#5613)
- **Verification:** Python `0/0/0` (`f43ac9a428141897`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DRO Conservatism Telescoping proving nominal, affine-DRO, and worst-case control costs `cNom <= cAff <= cWorst` satisfy `cNom <= cWorst` with exact additive conservatism split `(cAff - cNom) + (cWorst - cAff) = cWorst - cNom` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Distributionally Robust Linear Control Affine-Policy Sandwich Law) (`0/0/0`):** exact arithmetic audit (`f43ac9a428141897`).
