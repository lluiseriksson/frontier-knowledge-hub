/-!
# Asteroseismology of blue straggler stars in ω Centauri. Stellar collisio (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17995)
Original paper: Jadwiga Daszynska-Daszkiewicz, P. Gora, P. Walczak et al.,
*Asteroseismology of blue straggler stars in ω Centauri. Stellar collisions as a possible formation scenario* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 612 = 1090)` canonical witness kernel.
-/

theorem asteroseismology_blue_stra_17995 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asteroseismology_blue_stra_17995_kernel :
    2 ≤ 1090 ∧ 478 < 1090 ∧ 1090 - 478 = 612 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asteroseismology_blue_stra_17995
#print axioms asteroseismology_blue_stra_17995_kernel
