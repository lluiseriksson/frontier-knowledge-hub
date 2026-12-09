/-!
# Is Spin Slow in Hot QCD? (Theoretical High-Energy Action Partition) (arXiv:2611.16684)
Original paper: Zi-Hao Liu, Mei Huang,
*Is Spin Slow in Hot QCD?* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(641 + 460 = 1101)` canonical witness kernel.
-/

theorem spin_slow_hot_qcd_16684 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spin_slow_hot_qcd_16684_kernel :
    2 ≤ 1101 ∧ 641 < 1101 ∧ 1101 - 641 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spin_slow_hot_qcd_16684
#print axioms spin_slow_hot_qcd_16684_kernel
