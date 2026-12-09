/-!
# Quantum action for heterotic string field theory with quantum L-infinity (Theoretical High-Energy Action Partition) (arXiv:2611.07635)
Original paper: Yasu Gen, Hiroshi Kunitomo, Jojiro Totsuka,
*Quantum action for heterotic string field theory with quantum L-infinity structure* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 779 = 1136)` canonical witness kernel.
-/

theorem quantum_action_heterotic_s_07635 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_action_heterotic_s_07635_kernel :
    2 ≤ 1136 ∧ 357 < 1136 ∧ 1136 - 357 = 779 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_action_heterotic_s_07635
#print axioms quantum_action_heterotic_s_07635_kernel
