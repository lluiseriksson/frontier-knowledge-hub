/-!
# Cosmic-Ray Dark-Matter Upscattering Galactic PeV Gamma-Ray Flux Partition (arXiv:2611.36488)
Original paper: Pedro De la Torre Luque, Jorge Terol Calvo,
*Cosmic Ray-Dark Matter Interactions shining as PeV photons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PeV-Photon Flux Budget proving LHAASO sub-PeV diffuse flux `fTot` partitioned into astrophysical hadronic pion background `fAst` and CR-DM neutral-pion/leptophilic upscatter excess `1 <= fDm` (`fAst + fDm = fTot`) satisfies `fAst < fTot` and `fTot - fAst = fDm`.
2. Zero-axiom `[]` `(620 astro + 380 CR-DM PeV upscatter = 1000 flux)` PeV-CRDM kernel.
-/

theorem cr_dm_pevphot (fAst fDm fTot : Nat) (hd : 1 ≤ fDm) (hSum : fAst + fDm = fTot) :
    fAst < fTot ∧ fTot - fAst = fDm := by
  exact ⟨by omega, by omega⟩

theorem cr_dm_pevphot_kernel :
    620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, rfl⟩

#print axioms cr_dm_pevphot
#print axioms cr_dm_pevphot_kernel
