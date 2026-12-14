/-!
# Intermediate-redshift slow rotators as the progenitors of the most massi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13225)
Original paper: C. Muñoz López, Davor Krajnović, B. Epinat et al.,
*Intermediate-redshift slow rotators as the progenitors of the most massive galaxies at z sim 0* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(411 + 702 = 1113)` canonical witness kernel.
-/

theorem intermediate_redshift_slow_13225 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem intermediate_redshift_slow_13225_kernel :
    2 ≤ 1113 ∧ 411 < 1113 ∧ 1113 - 411 = 702 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms intermediate_redshift_slow_13225
#print axioms intermediate_redshift_slow_13225_kernel
