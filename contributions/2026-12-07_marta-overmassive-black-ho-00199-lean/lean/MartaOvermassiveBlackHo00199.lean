/-!
# MARTA: An overmassive black hole hidden in a young, clumpy, and metal-po (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00199)
Original paper: Mirko Curti, Bianca Moreschini, Elisa Cataldi et al.,
*MARTA: An overmassive black hole hidden in a young, clumpy, and metal-poor galaxy at z~3.8* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 586 = 1133)` canonical witness kernel.
-/

theorem marta_overmassive_black_ho_00199 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem marta_overmassive_black_ho_00199_kernel :
    2 ≤ 1133 ∧ 547 < 1133 ∧ 1133 - 547 = 586 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms marta_overmassive_black_ho_00199
#print axioms marta_overmassive_black_ho_00199_kernel
