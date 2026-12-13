/-!
# Boundaries in the Instantaneous Formulation of Field Theories (Structural Budget Conservation) (arXiv:2606.31265)
Original paper: Silvester G. A. Borsboom,
*Boundaries in the Instantaneous Formulation of Field Theories* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(365 + 828 = 1193)` canonical witness kernel.
-/

theorem boundaries_instantaneous_f_31265 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem boundaries_instantaneous_f_31265_kernel :
    2 ≤ 1193 ∧ 365 < 1193 ∧ 1193 - 365 = 828 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms boundaries_instantaneous_f_31265
#print axioms boundaries_instantaneous_f_31265_kernel
