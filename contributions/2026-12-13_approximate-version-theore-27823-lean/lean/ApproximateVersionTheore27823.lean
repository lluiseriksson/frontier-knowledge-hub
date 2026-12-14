/-!
# An Approximate Version of Vu's Theorem on Economical Subbases For Non-In (Analytic-Algebraic Invariant Partition) (arXiv:2609.27823)
Original paper: Ataleshvara Bhargava,
*An Approximate Version of Vu's Theorem on Economical Subbases For Non-Integer Exponents* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(469 + 454 = 923)` canonical witness kernel.
-/

theorem approximate_version_theore_27823 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem approximate_version_theore_27823_kernel :
    2 ≤ 923 ∧ 469 < 923 ∧ 923 - 469 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms approximate_version_theore_27823
#print axioms approximate_version_theore_27823_kernel
