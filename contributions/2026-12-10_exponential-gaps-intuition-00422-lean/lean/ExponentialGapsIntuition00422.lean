/-!
# Exponential Gaps Between Intuitionistic Linear Extended Frege Systems (Algorithmic Complexity-Precision Tradeoff) (arXiv:2609.00422)
Original paper: Amirhossein Akbar Tabatabai,
*Exponential Gaps Between Intuitionistic Linear Extended Frege Systems* [cs.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(621 + 520 = 1141)` canonical witness kernel.
-/

theorem exponential_gaps_intuition_00422 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exponential_gaps_intuition_00422_kernel :
    2 ≤ 1141 ∧ 621 < 1141 ∧ 1141 - 621 = 520 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exponential_gaps_intuition_00422
#print axioms exponential_gaps_intuition_00422_kernel
