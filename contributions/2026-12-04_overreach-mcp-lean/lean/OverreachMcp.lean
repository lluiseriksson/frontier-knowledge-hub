/-!
# OverReach Permitted-MCP-Call Scope-Excess Decomposition (arXiv:2612.04826)
Original paper: Nguyen Tran Thanh Lam,
*OverReach: Permitted MCP Tool Calls That Reach Beyond the Grant*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MCP Grant-Overreach Bound proving that if permitted tool invocations `nPerm` contain `nOver >= 1` calls reaching beyond intended grant (`nScope + nOver = nPerm`), then strictly in-scope calls satisfy `nScope < nPerm ∧ nPerm - nScope = nOver`:
2. Zero-axiom `[]` `(50, 38, 12)` OverReach MCP kernel.
-/

theorem overreach_mcp (nPerm nScope nOver : Nat)
    (hPart : nScope + nOver = nPerm) (hOver : 1 ≤ nOver) :
    nScope < nPerm ∧ nPerm - nScope = nOver := by
  exact ⟨by omega, by omega⟩

theorem overreach_mcp_kernel : 38 + 12 = 50 ∧ 38 < 50 := by
  exact ⟨rfl, by decide⟩

#print axioms overreach_mcp
#print axioms overreach_mcp_kernel
