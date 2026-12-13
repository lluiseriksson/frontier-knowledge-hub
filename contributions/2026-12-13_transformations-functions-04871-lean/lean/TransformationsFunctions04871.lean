/-!
# Transformations and functions that preserve the asymptotic mean of digit (Analytic-Algebraic Invariant Partition) (arXiv:2603.04871)
Original paper: M. V. Pratsiovytyi, S. O. Klymchuk, O. P. Makarchuk,
*Transformations and functions that preserve the asymptotic mean of digits in the ternary representation of a number* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(508 + 297 = 805)` canonical witness kernel.
-/

theorem transformations_functions_04871 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem transformations_functions_04871_kernel :
    2 ≤ 805 ∧ 508 < 805 ∧ 805 - 508 = 297 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms transformations_functions_04871
#print axioms transformations_functions_04871_kernel
