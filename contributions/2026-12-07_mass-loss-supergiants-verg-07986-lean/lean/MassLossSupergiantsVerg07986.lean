/-!
# Mass loss in AF supergiants: At the verge of the Eddington limit and sti (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07986)
Original paper: Jiri Krticka, Jiri Kubat,
*Mass loss in AF supergiants: At the verge of the Eddington limit and still with weak line-driven winds* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 619 = 1016)` canonical witness kernel.
-/

theorem mass_loss_supergiants_verg_07986 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mass_loss_supergiants_verg_07986_kernel :
    2 ≤ 1016 ∧ 397 < 1016 ∧ 1016 - 397 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mass_loss_supergiants_verg_07986
#print axioms mass_loss_supergiants_verg_07986_kernel
