# Sweep #464 — Central & Proper Central Codimensions: Constructive Lie-Nilpotent Rank-Nullity Telescope, Sharpness Algebras & Direct E_2 Linear-Algebra Audit (`arXiv:2612.02282`)

- **Date (UTC):** 2026-12-02T22:32:00Z
- **Original author(s):** Wesley Quaresma Cota & Filiphe Veiga ([arXiv:2612.02282](https://arxiv.org/abs/2612.02282))
- **Contribution:** `contributions/2026-12-02_central-proper-codimensions-lie-telescope-and-grassmann-sharpness-lean` (#447)
- **Verification:** Python `0/0/0` (`b96c6d574c5f53d6`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lie Telescope & Universal Sharpness Proofs (Lean 4 `5/5`, `0 Classical.choice`, `1` axiom-free):** proves the Rank-Nullity telescope of `thm:proper-ordinary-Lie-comparison` for arbitrary class `k`, proves exact all-`n` bounds for `E_2` (gap 2, exact slack `n`) and `A_7` (gap 1), and gives a zero-axiom `E_{2k}` comparison certificate.
  - **First-Principles `E_2` Multilinear Evaluation-Matrix Audit (`0/0/0`):** verifies `138` `E_{2k}` instances and directly computes exact rational ranks of all `n!` multilinear monomials on `E_2` (`n = 3, 4`), recovering `(4,1,3)` and `(7,1,6)` from first principles.
