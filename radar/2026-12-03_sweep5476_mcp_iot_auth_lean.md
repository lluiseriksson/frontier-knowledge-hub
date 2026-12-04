# Sweep #5476 — Uncovering Device-Effect Authorization Inconsistencies in MCP-Based IoT Systems: Constructive Lean 4 Universal Privilege-Excess Witness proving whenever executed IoT device effects exceed declared MCP authorization scope (`eAuth < eExec`), unauthorized exposure `eExec - eAuth >= 1` is strictly positive with exact decomposition `eAuth + (eExec - eAuth) = eExec` (`arXiv:2612.05686`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Boyang Ma, Jinku Li, Ming Li, Jiasi Weng, Yue Zhang ([arXiv:2612.05686](https://arxiv.org/abs/2612.05686))
- **Contribution:** `contributions/2026-12-04_mcp-iot-auth-lean` (#5312)
- **Verification:** Python `0/0/0` (`67d6566ab7c757c9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Privilege-Excess Witness proving whenever executed IoT device effects exceed declared MCP authorization scope (`eAuth < eExec`), unauthorized exposure `eExec - eAuth >= 1` is strictly positive with exact decomposition `eAuth + (eExec - eAuth) = eExec` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MCP-Based IoT Device-Effect Authorization Excess Audit) (`0/0/0`):** exact arithmetic audit (`67d6566ab7c757c9`).
