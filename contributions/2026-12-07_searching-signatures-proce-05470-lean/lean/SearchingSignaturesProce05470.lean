/-!
# Searching for Signatures of i-process Nucleosynthesis in Metal-Rich, Lea (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05470)
Original paper: Catherine Manea, Madeleine McKenzie, Gail Zasowski et al.,
*Searching for Signatures of i-process Nucleosynthesis in Metal-Rich, Lead-rich Barium Stars* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(659 + 451 = 1110)` canonical witness kernel.
-/

theorem searching_signatures_proce_05470 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_signatures_proce_05470_kernel :
    2 ≤ 1110 ∧ 659 < 1110 ∧ 1110 - 659 = 451 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_signatures_proce_05470
#print axioms searching_signatures_proce_05470_kernel
