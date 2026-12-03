# Sweep #509 — Codimension-4 Nilpotent Orbit Degenerations in Type A: Constructive Lean 4 Proofs of Conjugate-Square Moment Identity, Prefix-Balanced Row/Column Removal & Proposition codim4threecases Completeness (`arXiv:2612.02422`)

- **Date (UTC):** 2026-12-03T01:47:26Z
- **Original author(s):** Mengwei Hu ([arXiv:2612.02422](https://arxiv.org/abs/2612.02422))
- **Contribution:** `contributions/2026-12-02_codim4-nilpotent-degenerations-three-families-classification-lean` (#493)
- **Verification:** Python `0/0/0` (`c24e3996014a8038`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Moment Identity, Prefix-Balanced Row/Col Removal & 3-Family Classification (Lean 4 `4/4`, `0 Classical.choice`):** proves `sum (lambda'_j)^2 = sum (2i+1) lambda_i`, general prefix-balanced row & column removal invariance, exact `codim=4` for all 3 families, and kernel completeness for `n <= 8`.
  - **30,287-Pair Exhaustive `n = 1..15` Audit (`0/0/0`):** certifies `854/854` codimension-4 pairs reduce to Hu's 3 families (`{1: 247, 2: 525, 3: 82}`, `0` misses).
