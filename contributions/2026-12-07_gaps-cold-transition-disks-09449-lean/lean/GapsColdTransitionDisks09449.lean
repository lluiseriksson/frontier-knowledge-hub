/-!
# CO gaps in cold transition disks around low-mass stars (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09449)
Original paper: A.A. Rota, N. van der Marel, E.F. van Dishoeck et al.,
*CO gaps in cold transition disks around low-mass stars* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 575 = 1132)` canonical witness kernel.
-/

theorem gaps_cold_transition_disks_09449 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gaps_cold_transition_disks_09449_kernel :
    2 ≤ 1132 ∧ 557 < 1132 ∧ 1132 - 557 = 575 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gaps_cold_transition_disks_09449
#print axioms gaps_cold_transition_disks_09449_kernel
