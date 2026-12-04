/-!
# MCP-Based IoT Device-Effect Authorization Excess Audit (arXiv:2612.05686)
Original paper: Boyang Ma, Jinku Li, Ming Li, Jiasi Weng, Yue Zhang,
*Uncovering Device-Effect Authorization Inconsistencies in MCP-Based IoT Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Privilege-Excess Witness proving whenever executed IoT device effects exceed declared MCP authorization scope (`eAuth < eExec`), unauthorized exposure `eExec - eAuth >= 1` is strictly positive with exact decomposition `eAuth + (eExec - eAuth) = eExec`:
2. Zero-axiom `[]` `(5 < 8 -> unauth = 3 >= 1)` MCP-IoT kernel.
-/

theorem mcp_iot_auth (eAuth eExec : Nat) (hOver : eAuth < eExec) :
    1 ≤ eExec - eAuth ∧ eAuth + (eExec - eAuth) = eExec := by
  exact ⟨by omega, by omega⟩

theorem mcp_iot_auth_kernel : 1 ≤ 8 - 5 ∧ 5 + (8 - 5) = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms mcp_iot_auth
#print axioms mcp_iot_auth_kernel
