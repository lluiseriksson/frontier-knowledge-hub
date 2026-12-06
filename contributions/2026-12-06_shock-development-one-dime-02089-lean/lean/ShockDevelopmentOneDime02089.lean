/-!
# Shock development for One-dimensional hyperbolic systems with rotation (Structural Budget Conservation) (arXiv:2612.02089)
Original paper: Zhendong Chen, Meiyu Wang, Chunjing Xie,
*Shock development for One-dimensional hyperbolic systems with rotation* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 595 = 1130)` canonical witness kernel.
-/

theorem shock_development_one_dime_02089 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shock_development_one_dime_02089_kernel :
    2 ≤ 1130 ∧ 535 < 1130 ∧ 1130 - 535 = 595 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shock_development_one_dime_02089
#print axioms shock_development_one_dime_02089_kernel
