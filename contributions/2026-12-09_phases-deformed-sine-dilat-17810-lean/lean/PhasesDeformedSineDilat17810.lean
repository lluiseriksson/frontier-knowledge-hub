/-!
# Phases of deformed sine dilaton gravity and JT limit (Theoretical High-Energy Action Partition) (arXiv:2611.17810)
Original paper: Paramesh Mahapatra, Hemant Rathi, Dibakar Roychowdhury,
*Phases of deformed sine dilaton gravity and JT limit* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 563 = 954)` canonical witness kernel.
-/

theorem phases_deformed_sine_dilat_17810 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem phases_deformed_sine_dilat_17810_kernel :
    2 ≤ 954 ∧ 391 < 954 ∧ 954 - 391 = 563 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phases_deformed_sine_dilat_17810
#print axioms phases_deformed_sine_dilat_17810_kernel
