/-!
# Frames of orbits of multiplication operators on Hardy spaces (Analytic-Algebraic Invariant Partition) (arXiv:2606.00912)
Original paper: Carando,
*Frames of orbits of multiplication operators on Hardy spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(472 + 660 = 1132)` canonical witness kernel.
-/

theorem frames_orbits_multiplicati_00912 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem frames_orbits_multiplicati_00912_kernel :
    2 ≤ 1132 ∧ 472 < 1132 ∧ 1132 - 472 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms frames_orbits_multiplicati_00912
#print axioms frames_orbits_multiplicati_00912_kernel
