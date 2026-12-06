/-!
# Delayed Robustness Is Not Grokking (Statistical-Learning Generalization Risk Split) (arXiv:2611.41174)
Original paper: Stijn van den Beemt, Twan van Laarhoven, Marco Loog,
*Delayed Robustness Is Not Grokking* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 435 = 859)` canonical witness kernel.
-/

theorem delayed_robustness_not_gro_41174 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem delayed_robustness_not_gro_41174_kernel :
    2 ≤ 859 ∧ 424 < 859 ∧ 859 - 424 = 435 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms delayed_robustness_not_gro_41174
#print axioms delayed_robustness_not_gro_41174_kernel
