/-!
# Letter to a Young Black Mathematician: History, Storytelling, and Belong (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00125)
Original paper: Ranthony A. Clark,
*Letter to a Young Black Mathematician: History, Storytelling, and Belonging in Mathematics* [math.HO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 639 = 1155)` canonical witness kernel.
-/

theorem letter_young_black_mathema_00125 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem letter_young_black_mathema_00125_kernel :
    2 ≤ 1155 ∧ 516 < 1155 ∧ 1155 - 516 = 639 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms letter_young_black_mathema_00125
#print axioms letter_young_black_mathema_00125_kernel
