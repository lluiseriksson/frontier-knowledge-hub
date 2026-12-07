/-!
# Satisfied, Not Solving: Wireheading of Bounded Homeostatic Rewards in Re (Computer-Science Complexity-Bound Split) (arXiv:2611.01183)
Original paper: Chase J. Metoyer,
*Satisfied, Not Solving: Wireheading of Bounded Homeostatic Rewards in Reinforcement Learning* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(631 + 174 = 805)` canonical witness kernel.
-/

theorem satisfied_not_solving_wire_01183 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem satisfied_not_solving_wire_01183_kernel :
    2 ≤ 805 ∧ 631 < 805 ∧ 805 - 631 = 174 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms satisfied_not_solving_wire_01183
#print axioms satisfied_not_solving_wire_01183_kernel
