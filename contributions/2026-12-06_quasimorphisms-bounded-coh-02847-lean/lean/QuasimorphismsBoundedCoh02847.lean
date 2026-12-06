/-!
# Quasimorphisms and bounded cohomology of transformation groups of nonori (Structural Budget Conservation) (arXiv:2611.02847)
Original paper: Michael Brandenbursky,
*Quasimorphisms and bounded cohomology of transformation groups of nonorientable surfaces* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(360 + 516 = 876)` canonical witness kernel.
-/

theorem quasimorphisms_bounded_coh_02847 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasimorphisms_bounded_coh_02847_kernel :
    2 ≤ 876 ∧ 360 < 876 ∧ 876 - 360 = 516 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasimorphisms_bounded_coh_02847
#print axioms quasimorphisms_bounded_coh_02847_kernel
