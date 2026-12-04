/-!
# TurnBench v1 Shortcut-Contamination Effective-Evaluation Partition (arXiv:2612.05869)
Original paper: Gabriel Skantze,
*TurnBench (v1) Can Be Solved Without Predicting Turn-Taking: Lessons for Turn-Taking Benchmarks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shortcut-Contamination Reduction proving any positive count `1 <= nShort <= nTot` of shortcut-solvable items strictly shrinks genuine turn-taking coverage `nTot - nShort < nTot` with exact partition `(nTot - nShort) + nShort = nTot`:
2. Zero-axiom `[]` `(100 - 72 = 28 < 100)` TurnBench audit kernel.
-/

theorem turnbench_short (nTot nShort : Nat) (hPos : 1 ≤ nShort) (hLe : nShort ≤ nTot) :
    nTot - nShort < nTot ∧ (nTot - nShort) + nShort = nTot := by
  exact ⟨by omega, by omega⟩

theorem turnbench_short_kernel : 100 - 72 < 100 ∧ (100 - 72) + 72 = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms turnbench_short
#print axioms turnbench_short_kernel
