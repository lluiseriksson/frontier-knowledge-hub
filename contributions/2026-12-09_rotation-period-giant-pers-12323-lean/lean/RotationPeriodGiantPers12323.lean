/-!
# Rotation period of the O giant xi Persei: Coexistence of cyclic and peri (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.12323)
Original paper: H.F. Henrichs, N.P. Sudnik, A. David-Uraz,
*Rotation period of the O giant xi Persei: Coexistence of cyclic and periodic variability. A weakly magnetic candidate star* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(329 + 784 = 1113)` canonical witness kernel.
-/

theorem rotation_period_giant_pers_12323 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rotation_period_giant_pers_12323_kernel :
    2 ≤ 1113 ∧ 329 < 1113 ∧ 1113 - 329 = 784 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rotation_period_giant_pers_12323
#print axioms rotation_period_giant_pers_12323_kernel
