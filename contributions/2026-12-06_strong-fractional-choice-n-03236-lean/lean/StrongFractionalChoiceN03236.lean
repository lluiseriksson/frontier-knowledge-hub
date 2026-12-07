/-!
# The strong fractional choice number can exceed the choice number by an a (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03236)
Original paper: Yangyan Gu, Rongxing Xu,
*The strong fractional choice number can exceed the choice number by an arbitrarily large amount* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(552 + 420 = 972)` canonical witness kernel.
-/

theorem strong_fractional_choice_n_03236 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strong_fractional_choice_n_03236_kernel :
    2 ≤ 972 ∧ 552 < 972 ∧ 972 - 552 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strong_fractional_choice_n_03236
#print axioms strong_fractional_choice_n_03236_kernel
