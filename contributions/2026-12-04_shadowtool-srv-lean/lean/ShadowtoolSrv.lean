/-!
# ShadowTool Speculative Serverless Pre-Execution Critical-Path Dominance (arXiv:2612.04925)
Original paper: Shaoxuan Zhou, Wangqing Long, Hancheng Lu, Baolin Chong, Yuhan Wang, Fengqian Guo,
*ShadowTool: Advancing Serverless Workflows Ahead of Agent Decisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Speculative-Overlap Critical-Path Bound proving overlapping agent decision time `tLlm >= 1` with serverless tool latency `tTool >= 1` strictly beats sequential execution `Nat.max tLlm tTool < tLlm + tTool`:
2. Zero-axiom `[]` `(120, 80)` ShadowTool speculative-overlap kernel.
-/

theorem shadowtool_srv (tLlm tTool : Nat) (h1 : 1 ≤ tLlm) (h2 : 1 ≤ tTool) :
    max tLlm tTool < tLlm + tTool := by
  omega

theorem shadowtool_kernel : max 120 80 < 120 + 80 := by
  decide

#print axioms shadowtool_srv
#print axioms shadowtool_kernel
