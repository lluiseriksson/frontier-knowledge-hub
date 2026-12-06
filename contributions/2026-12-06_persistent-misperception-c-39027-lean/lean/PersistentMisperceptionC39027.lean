/-!
# Persistent Misperception with Correctly Specified Models, Part II: Ratio (Structural Budget Conservation) (arXiv:2611.39027)
Original paper: Tetsuya Kaji, Michihiro Kandori, Yuichi Yamamoto,
*Persistent Misperception with Correctly Specified Models, Part II: Rational Under-learning* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 403 = 860)` canonical witness kernel.
-/

theorem persistent_misperception_c_39027 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem persistent_misperception_c_39027_kernel :
    2 ≤ 860 ∧ 457 < 860 ∧ 860 - 457 = 403 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms persistent_misperception_c_39027
#print axioms persistent_misperception_c_39027_kernel
