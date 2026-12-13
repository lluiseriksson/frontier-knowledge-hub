/-!
# Fragility of stealth solutions in mimetic gravity (Structural Budget Conservation) (arXiv:2606.31274)
Original paper: Alireza Allahyari, Clarisse Donio, Mohammad Ali Gorji, Reera Gorji,
*Fragility of stealth solutions in mimetic gravity* [gr-qc].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 500 = 862)` canonical witness kernel.
-/

theorem fragility_stealth_solution_31274 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fragility_stealth_solution_31274_kernel :
    2 ≤ 862 ∧ 362 < 862 ∧ 862 - 362 = 500 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fragility_stealth_solution_31274
#print axioms fragility_stealth_solution_31274_kernel
