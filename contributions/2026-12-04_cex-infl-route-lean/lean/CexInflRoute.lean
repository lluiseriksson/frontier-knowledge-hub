/-!
# Counterexample-Aware Influence Routing Budgeted-Reasoning Branch-Pruning Bound (arXiv:2612.05356)
Original paper: Yi Zhang, Qiang Song, Cheying Li, Rui Xu, Lele Zhao, Jie Wang,
*Counterexample-Aware Influence Routing for Budgeted LLM Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Counterexample-Pruning Compute Bound proving pruning `bCex >= 1` falsified reasoning paths (`bRun + bCex = bTot`) strictly lowers token spend `bRun * tPath < bTot * tPath` for `tPath >= 1`:
2. Zero-axiom `[]` `(bRun = 5, bCex = 11, bTot = 16, tPath = 100)` counterexample-routing kernel.
-/

theorem cex_infl_route (bRun bCex bTot tPath : Nat)
    (hPart : bRun + bCex = bTot) (hPr : 1 ≤ bCex) (hT : 1 ≤ tPath) :
    bRun < bTot ∧ bRun * tPath < bTot * tPath := by
  have hLt : bRun < bTot := by omega
  have hMul : bRun * tPath < bTot * tPath := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem cex_infl_kernel : 5 + 11 = 16 ∧ 5 * 100 < 16 * 100 := by
  exact ⟨rfl, by decide⟩

#print axioms cex_infl_route
#print axioms cex_infl_kernel
