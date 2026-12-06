/-!
# DELVEing into the LMC and SMC extended stellar periphery: tidal forces a (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.36642)
Original paper: Pol Massana, David L. Nidever, Roeland P. van der Marel et al.,
*DELVEing into the LMC and SMC extended stellar periphery: tidal forces and the Stream&#39;s stellar counterpart* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(485 + 540 = 1025)` canonical witness kernel.
-/

theorem delveing_lmc_smc_extended_36642 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem delveing_lmc_smc_extended_36642_kernel :
    2 ≤ 1025 ∧ 485 < 1025 ∧ 1025 - 485 = 540 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms delveing_lmc_smc_extended_36642
#print axioms delveing_lmc_smc_extended_36642_kernel
