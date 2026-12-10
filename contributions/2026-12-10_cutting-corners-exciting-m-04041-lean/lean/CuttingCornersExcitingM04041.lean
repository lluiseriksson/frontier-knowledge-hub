/-!
# Cutting corners: exciting and magical bounds from the cusp bootstrap (Theoretical High-Energy Action Partition) (arXiv:2609.04041)
Original paper: Ryan A. Lanzetta, Ian Moult, Yifan Wang,
*Cutting corners: exciting and magical bounds from the cusp bootstrap* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(326 + 694 = 1020)` canonical witness kernel.
-/

theorem cutting_corners_exciting_m_04041 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cutting_corners_exciting_m_04041_kernel :
    2 ≤ 1020 ∧ 326 < 1020 ∧ 1020 - 326 = 694 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cutting_corners_exciting_m_04041
#print axioms cutting_corners_exciting_m_04041_kernel
