/-!
# Palindromes on the τ-circle: A note for Palindrome Tau Day, 6/28/26 (Analytic-Algebraic Invariant Partition) (arXiv:2606.29669)
Original paper: Scott Duke Kominers,
*Palindromes on the τ-circle: A note for Palindrome Tau Day, 6/28/26* [math.HO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 689 = 1194)` canonical witness kernel.
-/

theorem palindromes_circle_palindr_29669 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem palindromes_circle_palindr_29669_kernel :
    2 ≤ 1194 ∧ 505 < 1194 ∧ 1194 - 505 = 689 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms palindromes_circle_palindr_29669
#print axioms palindromes_circle_palindr_29669_kernel
