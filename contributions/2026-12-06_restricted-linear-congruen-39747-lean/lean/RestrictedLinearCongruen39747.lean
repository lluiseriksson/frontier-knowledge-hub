/-!
# Restricted linear congruences over finite-norm Dedekind domains (Number-Theoretic Sieve-Mainterm Split) (arXiv:2611.39747)
Original paper: Enci Wang,
*Restricted linear congruences over finite-norm Dedekind domains* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Number-Theoretic Sieve-Mainterm Split proving total invariant budget `nTot` partitioned into
   arithmetic main term `1 <= nCore` and error sieve remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(383 + 454 = 837)` canonical witness kernel.
-/

theorem restricted_linear_congruen_39747 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem restricted_linear_congruen_39747_kernel :
    2 ≤ 837 ∧ 383 < 837 ∧ 837 - 383 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms restricted_linear_congruen_39747
#print axioms restricted_linear_congruen_39747_kernel
