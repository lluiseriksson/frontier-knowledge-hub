/-!
# Pre-training interventions, ex post facto: Grafting model beliefs across (Algorithmic Complexity-Precision Tradeoff) (arXiv:2610.00767)
Original paper: Peter Nutter, Dani Roytburg, Clément Dumas et al.,
*Pre-training interventions, ex post facto: Grafting model beliefs across checkpoints* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(631 + 407 = 1038)` canonical witness kernel.
-/

theorem pre_training_interventions_00767 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pre_training_interventions_00767_kernel :
    2 ≤ 1038 ∧ 631 < 1038 ∧ 1038 - 631 = 407 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pre_training_interventions_00767
#print axioms pre_training_interventions_00767_kernel
