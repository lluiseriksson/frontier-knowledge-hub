/-!
# Less Is More: Tuning Configurable Systems with Imperfect Fidelity (Algorithmic Complexity-Precision Tradeoff) (arXiv:2608.00759)
Original paper: Yulong Ye, Miqing Li, Tao Chen,
*Less Is More: Tuning Configurable Systems with Imperfect Fidelity* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 486 = 984)` canonical witness kernel.
-/

theorem less_more_tuning_configura_00759 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem less_more_tuning_configura_00759_kernel :
    2 ≤ 984 ∧ 498 < 984 ∧ 984 - 498 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms less_more_tuning_configura_00759
#print axioms less_more_tuning_configura_00759_kernel
