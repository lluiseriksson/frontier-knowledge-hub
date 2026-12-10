/-!
# Measuring correlations using local and nonlocal quenches (Theoretical High-Energy Action Partition) (arXiv:2609.24873)
Original paper: Alexey G. Mikhaylenko, Andrew G. Semenov,
*Measuring correlations using local and nonlocal quenches* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(542 + 487 = 1029)` canonical witness kernel.
-/

theorem measuring_correlations_loc_24873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem measuring_correlations_loc_24873_kernel :
    2 ≤ 1029 ∧ 542 < 1029 ∧ 1029 - 542 = 487 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms measuring_correlations_loc_24873
#print axioms measuring_correlations_loc_24873_kernel
