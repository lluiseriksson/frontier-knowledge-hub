# Sweep #690 — Variance of the Digits of 1/p in the General Case: Constructive Lean 4 Universal Midy Complementary Step, Centered Variance Law & Zero-Axiom [] Non-Midy 1/7 Base-2 Witness (`arXiv:2612.04006`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Kurt Girstmair ([arXiv:2612.04006](https://arxiv.org/abs/2612.04006))
- **Contribution:** `contributions/2026-12-03_digit-variance-one-over-p-midy-step-and-nonmidy-witness-lean` (#672)
- **Verification:** Python `0/0/0` (`f4571840e17580d5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Midy Complementary Step & Zero-Axiom `[]` Non-Midy `1/7` Contrast (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `r_1 + r_2 = p -> d_1 + d_2 = b - 1` & `r_1' + r_2' = p`, centered variance law, and `1/7` base-2 vs base-10 witness.
  - **Multi-Base `1/p` Digit-Variance & Remainder Conservation Audit (`p < 60`) (`0/0/0`):** verifies `p * sum d_k == (b - 1) * sum r_k` and exact variances across Midy and non-Midy regimes.
