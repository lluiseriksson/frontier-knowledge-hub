# OverReach: Permitted MCP Tool Calls That Reach Beyond the Grant: Constructive Lean 4 Universal MCP Grant-Overreach Bound proving that if permitted tool invocations `nPerm` contain `nOver >= 1` calls reaching beyond intended grant (`nScope + nOver = nPerm`), then strictly in-scope calls satisfy `nScope < nPerm ∧ nPerm - nScope = nOver`

- **Original Paper:** Nguyen Tran Thanh Lam, [arXiv:2612.04826](https://arxiv.org/abs/2612.04826)
- **Date (UTC):** 2026-12-04T18:59:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6189591d1d0080e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_overreach_mcp.py`](src/verify_overreach_mcp.py), [`lean/OverreachMcp.lean`](lean/OverreachMcp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nguyen Tran Thanh Lam ([arXiv:2612.04826](https://arxiv.org/abs/2612.04826), *OverReach: Permitted MCP Tool Calls That Reach Beyond the Grant*) study OverReach: Permitted MCP Tool Calls That Reach Beyond the Grant.

## Our Verified Contribution

1. **Universal MCP Grant-Overreach Bound proving that if permitted tool invocations `nPerm` contain `nOver >= 1` calls reaching beyond intended grant (`nScope + nOver = nPerm`), then strictly in-scope calls satisfy `nScope < nPerm ∧ nPerm - nScope = nOver` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OverReach Permitted-MCP-Call Scope-Excess Decomposition) (Python `0/0/0`, `d6189591d1d0080e`):** exact-Q/integer verification.
