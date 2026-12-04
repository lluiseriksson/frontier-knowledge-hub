# Sweep #5507 — Erlang in ACL2: A Continuation-Passing Style Evaluator: Constructive Lean 4 Universal CPS Fuel-Clock Conservation proving consuming `1 <= k <= fuel` evaluator steps strictly decreases remaining fuel `fuel - k < fuel` with exact step-plus-remainder conservation `(fuel - k) + k = fuel` (`arXiv:2612.05751`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Kuter Bora (Max Planck Institute for Security and Privacy), Mark R. Greenstreet (The University of British Columbia) ([arXiv:2612.05751](https://arxiv.org/abs/2612.05751))
- **Contribution:** `contributions/2026-12-04_erlang-cps-acl2-lean` (#5343)
- **Verification:** Python `0/0/0` (`cba9cd178e01b373`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal CPS Fuel-Clock Conservation proving consuming `1 <= k <= fuel` evaluator steps strictly decreases remaining fuel `fuel - k < fuel` with exact step-plus-remainder conservation `(fuel - k) + k = fuel` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Erlang CPS Evaluator Fuel-Clock Measure Descent in ACL2) (`0/0/0`):** exact arithmetic audit (`cba9cd178e01b373`).
