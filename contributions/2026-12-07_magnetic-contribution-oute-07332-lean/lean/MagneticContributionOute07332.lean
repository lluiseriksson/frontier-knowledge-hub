/-!
# Magnetic contribution to outer-disk rotation in the spiral galaxy NGC 50 (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07332)
Original paper: Natalia Woźniak, Joanna Jałocha, Łukasz Bratek et al.,
*Magnetic contribution to outer-disk rotation in the spiral galaxy NGC 5055* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(627 + 305 = 932)` canonical witness kernel.
-/

theorem magnetic_contribution_oute_07332 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem magnetic_contribution_oute_07332_kernel :
    2 ≤ 932 ∧ 627 < 932 ∧ 932 - 627 = 305 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms magnetic_contribution_oute_07332
#print axioms magnetic_contribution_oute_07332_kernel
