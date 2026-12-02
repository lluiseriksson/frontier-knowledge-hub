# Sweep #411 — Strategyproof Mechanisms for 2-Exchange Systems: Constructive Lean 4 2-to-1 Charging Proof (lem:nice-systems-2-cb) & Pure-Q 6.018-Approximation Cert (`arXiv:2612.01278`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Javier Cembrano, Max Klimm & Martin Knaack ([arXiv:2612.01278](https://arxiv.org/abs/2612.01278))
- **Contribution:** `contributions/2026-12-02_2-exchange-strategyproof-mechanisms-charging-and-pure-q-6p018-lean` (#394)
- **Verification:** Python `0/0/0` (`271c6a33606be7d9`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`3/3`, `0 Classical.choice`, `1` axiom-free):** proves `w(OPT) <= 2*w(Greedy)` via 2-to-1 charging (`lem:nice-systems-2-cb`), exact BucketQuota ratio composition (`thm:nice-systems`), and zero-axiom kernel verification of `f(57/10) < 6.018` (`cor:nice-systems`) and `sp_factor(57/10) = 67/47 < 3/2`.
  - **Exact Pure-`Q` Log-Series Certification:** uses `57/10 = (3/2)^4 * (152/135)` alternating Taylor brackets in `Q` to prove `f(5.7) in (6.01796, 6.01797) < 6.018`, strictly beating `5.65` and `5.75`.
