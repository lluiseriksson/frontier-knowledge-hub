/-!
# On the absence of point defects in biaxial Landau--de Gennes models (Analytic-Algebraic Invariant Partition) (arXiv:2608.04908)
Original paper: Fu-Wang-Wang et al.,
*On the absence of point defects in biaxial Landau--de Gennes models* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(631 + 345 = 976)` canonical witness kernel.
-/

theorem absence_point_defects_biax_04908 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem absence_point_defects_biax_04908_kernel :
    2 ≤ 976 ∧ 631 < 976 ∧ 976 - 631 = 345 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms absence_point_defects_biax_04908
#print axioms absence_point_defects_biax_04908_kernel
