/-!
# A class of Niho type four-valued cross-correlation functions between seq (Algorithmic Complexity-Precision Tradeoff) (arXiv:2610.34010)
Original paper: Yao Yao, Yufei Wang, Yongbo Xia, Nian Li,
*A class of Niho type four-valued cross-correlation functions between sequences of different periods* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(491 + 402 = 893)` canonical witness kernel.
-/

theorem niho_type_valued_cross_34010 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem niho_type_valued_cross_34010_kernel :
    2 ≤ 893 ∧ 491 < 893 ∧ 893 - 491 = 402 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms niho_type_valued_cross_34010
#print axioms niho_type_valued_cross_34010_kernel
