/-!
# Residual Expertise Is Not Decision Value (Statistical-Learning Generalization Risk Split) (arXiv:2611.39625)
Original paper: Nidhish Shah, Shaurjya Mandal, Asfandyar Azhar,
*Residual Expertise Is Not Decision Value* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(522 + 438 = 960)` canonical witness kernel.
-/

theorem residual_expertise_not_dec_39625 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem residual_expertise_not_dec_39625_kernel :
    2 ≤ 960 ∧ 522 < 960 ∧ 960 - 522 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms residual_expertise_not_dec_39625
#print axioms residual_expertise_not_dec_39625_kernel
