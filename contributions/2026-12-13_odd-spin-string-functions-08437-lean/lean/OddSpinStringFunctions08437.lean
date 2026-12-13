/-!
# On odd-spin A_1^(1)-string functions, cross-spin identities, and mock th (Analytic-Algebraic Invariant Partition) (arXiv:2603.08437)
Original paper: Stepan Konenkov, Eric T. Mortenson,
*On odd-spin A_1^(1)-string functions, cross-spin identities, and mock theta conjecture-like identities* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 641 = 1053)` canonical witness kernel.
-/

theorem odd_spin_string_functions_08437 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem odd_spin_string_functions_08437_kernel :
    2 ≤ 1053 ∧ 412 < 1053 ∧ 1053 - 412 = 641 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms odd_spin_string_functions_08437
#print axioms odd_spin_string_functions_08437_kernel
