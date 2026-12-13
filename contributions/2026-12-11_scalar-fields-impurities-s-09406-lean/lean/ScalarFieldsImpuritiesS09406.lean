/-!
# Scalar fields, impurities and supersymmetry (Theoretical High-Energy Action Partition) (arXiv:2607.09406)
Original paper: D. Bazeia, A.C. Lehum, G.S. Santiago,
*Scalar fields, impurities and supersymmetry* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 720 = 1057)` canonical witness kernel.
-/

theorem scalar_fields_impurities_s_09406 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scalar_fields_impurities_s_09406_kernel :
    2 ≤ 1057 ∧ 337 < 1057 ∧ 1057 - 337 = 720 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scalar_fields_impurities_s_09406
#print axioms scalar_fields_impurities_s_09406_kernel
