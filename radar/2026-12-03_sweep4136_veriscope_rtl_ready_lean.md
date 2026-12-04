# Sweep #4136 — VeriScope: Measuring Verification-Ready Verilog Artifacts: Constructive Lean 4 Universal RTL-readiness funnel proving whenever verification-ready Verilog artifacts `v` satisfy `v <= c <= g` against compiling `c` and total generated `g`, compile drops plus verification drops equal exact total drops (`(g - c) + (c - v) = g - v`) (`arXiv:2612.01356`)

- **Date (UTC):** 2026-12-04T09:45:21Z
- **Original author(s):** Wei Zhang, Jian Yang, Jiajun Wu, Junhang Cheng, Chufan He, Yihang Lou ([arXiv:2612.01356](https://arxiv.org/abs/2612.01356))
- **Contribution:** `contributions/2026-12-04_veriscope-rtl-ready-lean` (#4036)
- **Verification:** Python `0/0/0` (`bd71841be572b880`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal RTL-readiness funnel proving whenever verification-ready Verilog artifacts `v` satisfy `v <= c <= g` against compiling `c` and total generated `g`, compile drops plus verification drops equal exact total drops (`(g - c) + (c - v) = g - v`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VeriScope Verilog Verification-Readiness Funnel Conservation) (`0/0/0`):** exact arithmetic audit (`bd71841be572b880`).
