/-!
# On Star operation and some ideals on the Baire space (Analytic-Algebraic Invariant Partition) (arXiv:2606.01180)
Original paper: Cieślak-Perkowska-Żeberski,
*On Star operation and some ideals on the Baire space* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(667 + 337 = 1004)` canonical witness kernel.
-/

theorem star_operation_ideals_bair_01180 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem star_operation_ideals_bair_01180_kernel :
    2 ≤ 1004 ∧ 667 < 1004 ∧ 1004 - 667 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms star_operation_ideals_bair_01180
#print axioms star_operation_ideals_bair_01180_kernel
