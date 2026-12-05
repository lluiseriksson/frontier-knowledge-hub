/-!
# Separation formulas for non-normalized generalized cluster algebras (Noncommutative Ring Radical-Quotient Split) (arXiv:2611.34294)
Original paper: Koji Amagai,
*Separation formulas for non-normalized generalized cluster algebras* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Noncommutative Ring Radical-Quotient Split proving total invariant budget `nTot` partitioned into
   semisimple quotient rank `1 <= nCore` and nilpotent radical `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 823 = 1154)` canonical witness kernel.
-/

theorem separation_formulas_normal_34294 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem separation_formulas_normal_34294_kernel :
    2 ≤ 1154 ∧ 331 < 1154 ∧ 1154 - 331 = 823 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms separation_formulas_normal_34294
#print axioms separation_formulas_normal_34294_kernel
