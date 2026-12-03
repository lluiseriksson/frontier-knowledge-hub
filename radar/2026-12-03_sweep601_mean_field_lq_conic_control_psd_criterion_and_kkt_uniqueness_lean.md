# Sweep #601 — Mean-Field Linear-Quadratic Control with Conic Input Constraints: Constructive Lean 4 Exact PSD Criterion (Q >= 0, Q+Qbar >= 0) & KKT Quadratic Excess Uniqueness (`arXiv:2612.01600`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Juan Li, Xun Li, Yanwei Li & Sheng Luo ([arXiv:2612.01600](https://arxiv.org/abs/2612.01600))
- **Contribution:** `contributions/2026-12-03_mean-field-lq-conic-control-psd-criterion-and-kkt-uniqueness-lean` (#585)
- **Verification:** Python `0/0/0` (`268bdb8522988a4e`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Mean-Field LQ PSD Criterion & Conic KKT Uniqueness (Lean 4 `4/4`, `0 Classical.choice`):** proves `Q E[x^2] + Qbar (E[x])^2 >= 0` iff `Q >= 0 ∧ Q+Qbar >= 0`, exact KKT excess `>= R(v-u*)^2`, and strict conic control uniqueness.
  - **Mean-Field & Conic KKT Audit (`0/0/0`):** verifies 16 mean-field decompositions, counterexample witnesses, and 100 KKT excess identities.
