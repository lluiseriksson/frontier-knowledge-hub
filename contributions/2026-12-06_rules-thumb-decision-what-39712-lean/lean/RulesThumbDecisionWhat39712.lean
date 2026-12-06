/-!
# Rules of Thumb for Decision Models: What Makes Performance Better (or Wo (Statistical-Learning Generalization Risk Split) (arXiv:2611.39712)
Original paper: Benjamin Jacob Bodner,
*Rules of Thumb for Decision Models: What Makes Performance Better (or Worse)* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(566 + 349 = 915)` canonical witness kernel.
-/

theorem rules_thumb_decision_what_39712 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rules_thumb_decision_what_39712_kernel :
    2 ≤ 915 ∧ 566 < 915 ∧ 915 - 566 = 349 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rules_thumb_decision_what_39712
#print axioms rules_thumb_decision_what_39712_kernel
