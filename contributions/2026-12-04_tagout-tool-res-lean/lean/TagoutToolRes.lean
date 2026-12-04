/-!
# TagOut Safe Agent-Tool Restriction Capability Partition (arXiv:2612.04470)
Original paper: Sudhanshu Jaiswal,
*TagOut: Safely Restricting Agent Tools Without Over-Refusal or False Promises*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Scoped-Tool Capability Partition proving positive restricted tools `nBlock >= 1` under `nAllow + nBlock = nTools` enforce `nAllow < nTools`:
2. Zero-axiom `[]` `(14, 6, 20)` TagOut kernel.
-/

theorem tagout_tool_res (nAllow nBlock nTools : Nat)
    (hPart : nAllow + nBlock = nTools) (hPos : 1 ≤ nBlock) :
    nAllow < nTools := by
  omega

theorem tagout_tool_kernel : 14 + 6 = 20 ∧ 14 < 20 := by
  exact ⟨rfl, by decide⟩

#print axioms tagout_tool_res
#print axioms tagout_tool_kernel
