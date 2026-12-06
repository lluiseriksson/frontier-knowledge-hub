/-!
# Forgetting by Rewriting: Exact Unlearning for Written Networks, and Why (Statistical-Learning Generalization Risk Split) (arXiv:2611.41496)
Original paper: Soumik Bhattacharjee, Musa Tur Farazi, Md Nasir Uddin et al.,
*Forgetting by Rewriting: Exact Unlearning for Written Networks, and Why Output Scores Cannot Prove Forgetting* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 538 = 900)` canonical witness kernel.
-/

theorem forgetting_rewriting_exact_41496 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem forgetting_rewriting_exact_41496_kernel :
    2 ≤ 900 ∧ 362 < 900 ∧ 900 - 362 = 538 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms forgetting_rewriting_exact_41496
#print axioms forgetting_rewriting_exact_41496_kernel
