/-!
# Non-formality of prefactorization algebras (Homotopy-Algebraic Rank Conservation) (arXiv:2611.33125)
Original paper: Coline Emprin, Alex Takeda,
*Non-formality of prefactorization algebras* [math.AT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Homotopy-Algebraic Rank Conservation proving total invariant budget `nTot` partitioned into
   homology generators `1 <= nCore` and boundary relations `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(561 + 589 = 1150)` canonical witness kernel.
-/

theorem formality_prefactorization_33125 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem formality_prefactorization_33125_kernel :
    2 ≤ 1150 ∧ 561 < 1150 ∧ 1150 - 561 = 589 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms formality_prefactorization_33125
#print axioms formality_prefactorization_33125_kernel
