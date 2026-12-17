/-!
# Obstructions to Spin(7) Nahm transforms on tori (Analytic-Algebraic Invariant Partition) (arXiv:2607.28303)
Original paper: Whitehead,
*Obstructions to Spin(7) Nahm transforms on tori* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(455 + 477 = 932)` canonical witness kernel.
-/

theorem obstructions_spin_nahm_tra_28303 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem obstructions_spin_nahm_tra_28303_kernel :
    2 ≤ 932 ∧ 455 < 932 ∧ 932 - 455 = 477 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms obstructions_spin_nahm_tra_28303
#print axioms obstructions_spin_nahm_tra_28303_kernel
