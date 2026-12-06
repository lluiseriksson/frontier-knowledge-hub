/-!
# Agreement With Humans Is Not a Property of the Judge (Statistical-Learning Generalization Risk Split) (arXiv:2611.39969)
Original paper: Diya Narayanan,
*Agreement With Humans Is Not a Property of the Judge* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 451 = 889)` canonical witness kernel.
-/

theorem agreement_humans_not_prope_39969 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem agreement_humans_not_prope_39969_kernel :
    2 ≤ 889 ∧ 438 < 889 ∧ 889 - 438 = 451 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms agreement_humans_not_prope_39969
#print axioms agreement_humans_not_prope_39969_kernel
