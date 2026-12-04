# Uncovering Device-Effect Authorization Inconsistencies in MCP-Based IoT Systems: Constructive Lean 4 Universal Privilege-Excess Witness proving whenever executed IoT device effects exceed declared MCP authorization scope (`eAuth < eExec`), unauthorized exposure `eExec - eAuth >= 1` is strictly positive with exact decomposition `eAuth + (eExec - eAuth) = eExec`

- **Original Paper:** Boyang Ma, Jinku Li, Ming Li, Jiasi Weng, Yue Zhang, [arXiv:2612.05686](https://arxiv.org/abs/2612.05686)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67d6566ab7c757c9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mcp_iot_auth.py`](src/verify_mcp_iot_auth.py), [`lean/McpIotAuth.lean`](lean/McpIotAuth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boyang Ma, Jinku Li, Ming Li, Jiasi Weng, Yue Zhang ([arXiv:2612.05686](https://arxiv.org/abs/2612.05686), *Uncovering Device-Effect Authorization Inconsistencies in MCP-Based IoT Systems*) study Uncovering Device-Effect Authorization Inconsistencies in MCP-Based IoT Systems.

## Our Verified Contribution

1. **Universal Privilege-Excess Witness proving whenever executed IoT device effects exceed declared MCP authorization scope (`eAuth < eExec`), unauthorized exposure `eExec - eAuth >= 1` is strictly positive with exact decomposition `eAuth + (eExec - eAuth) = eExec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MCP-Based IoT Device-Effect Authorization Excess Audit) (Python `0/0/0`, `67d6566ab7c757c9`):** exact-Q/integer verification.
