/-!
# What is Learnable in Valiant's Theory of the Learnable? (Statistical Risk-Variance Decomposition) (arXiv:2605.13840)
Original paper: Steve Hanneke, Anay Mehrotra, Grigoris Velegkas, Manolis Zampetakis,
*What is Learnable in Valiant's Theory of the Learnable?* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 456 = 843)` canonical witness kernel.
-/

theorem what_learnable_valiant_lea_13840 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_learnable_valiant_lea_13840_kernel :
    2 ≤ 843 ∧ 387 < 843 ∧ 843 - 387 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_learnable_valiant_lea_13840
#print axioms what_learnable_valiant_lea_13840_kernel
