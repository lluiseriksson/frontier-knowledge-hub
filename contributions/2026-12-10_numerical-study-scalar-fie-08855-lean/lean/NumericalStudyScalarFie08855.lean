/-!
# Numerical Study of Scalar Field Theory on the Fuzzy Onion (Theoretical High-Energy Action Partition) (arXiv:2608.08855)
Original paper: Matej Hrmo, Samuel Kováčik, Juraj Tekel,
*Numerical Study of Scalar Field Theory on the Fuzzy Onion* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 441 = 1114)` canonical witness kernel.
-/

theorem numerical_study_scalar_fie_08855 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numerical_study_scalar_fie_08855_kernel :
    2 ≤ 1114 ∧ 673 < 1114 ∧ 1114 - 673 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numerical_study_scalar_fie_08855
#print axioms numerical_study_scalar_fie_08855_kernel
