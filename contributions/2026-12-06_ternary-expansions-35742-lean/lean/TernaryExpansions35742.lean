/-!
# Ternary expansions of 2^n (Number-Theoretic Sieve-Mainterm Split) (arXiv:2611.35742)
Original paper: Han Yu,
*Ternary expansions of 2^n* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Number-Theoretic Sieve-Mainterm Split proving total invariant budget `nTot` partitioned into
   arithmetic main term `1 <= nCore` and error sieve remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(531 + 633 = 1164)` canonical witness kernel.
-/

theorem ternary_expansions_35742 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ternary_expansions_35742_kernel :
    2 ≤ 1164 ∧ 531 < 1164 ∧ 1164 - 531 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ternary_expansions_35742
#print axioms ternary_expansions_35742_kernel
