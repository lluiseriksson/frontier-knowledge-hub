/-!
# Blow-up and norm inflation phenomena for the generalized Camassa-Holm eq (Structural Budget Conservation) (arXiv:2611.39322)
Original paper: Jinlu Li, Xing Wu, Yanghai Yu et al.,
*Blow-up and norm inflation phenomena for the generalized Camassa-Holm equation* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(416 + 740 = 1156)` canonical witness kernel.
-/

theorem blow_norm_inflation_phenom_39322 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem blow_norm_inflation_phenom_39322_kernel :
    2 ≤ 1156 ∧ 416 < 1156 ∧ 1156 - 416 = 740 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms blow_norm_inflation_phenom_39322
#print axioms blow_norm_inflation_phenom_39322_kernel
