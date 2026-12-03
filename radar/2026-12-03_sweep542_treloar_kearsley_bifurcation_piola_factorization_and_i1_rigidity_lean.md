# Sweep #542 — Avoiding the Treloar-Kearsley Bifurcation: Constructive Lean 4 Exact Mooney-Rivlin Piola-Stress Factorization, Pure I_1 Rigidity & Asymmetric c_2 > 0 Witness (`arXiv:2612.02309`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Jendrik Voss, Afshin Anssari-Benam & Robert J. Martin ([arXiv:2612.02309](https://arxiv.org/abs/2612.02309))
- **Contribution:** `contributions/2026-12-03_treloar-kearsley-bifurcation-piola-factorization-and-i1-rigidity-lean` (#526)
- **Verification:** Python `0/0/0` (`d23b1baebae504d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Mooney–Rivlin Piola Factorization & Pure `I_1` Rigidity (Lean 4 `2/2`, `0 Classical.choice`):** proves the exact `F_1 - F_2` algebraic factorization, `c_2 = 0` Treloar–Kearsley exclusion (`F_1 = F_2 <-> l_1 = l_2`), and `c_2 > 0` sign-reversal witness.
  - **341-Check Equibiaxial Elasticity Audit (`0/0/0`):** verifies `216` exact rational Piola-stress states (`40` bifurcation sign-flips) and `125` `I_1` AM–GM inequalities.
