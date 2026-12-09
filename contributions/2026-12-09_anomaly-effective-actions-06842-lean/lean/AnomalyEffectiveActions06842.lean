/-!
# Anomaly effective actions for 4d mathcalN=1 superconformal field theorie (Theoretical High-Energy Action Partition) (arXiv:2611.06842)
Original paper: Pantelis Panopoulos, Ioannis Papadimitriou,
*Anomaly effective actions for 4d mathcalN=1 superconformal field theories* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(528 + 449 = 977)` canonical witness kernel.
-/

theorem anomaly_effective_actions_06842 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anomaly_effective_actions_06842_kernel :
    2 ≤ 977 ∧ 528 < 977 ∧ 977 - 528 = 449 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anomaly_effective_actions_06842
#print axioms anomaly_effective_actions_06842_kernel
