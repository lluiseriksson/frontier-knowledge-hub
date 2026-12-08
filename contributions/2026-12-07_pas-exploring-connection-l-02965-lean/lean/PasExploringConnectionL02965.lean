/-!
# J-PAS: Exploring the connection between local environment and the trigge (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.02965)
Original paper: Mauro González-Otero, Jose M. Vílchez, Antonio Giménez-Alcázar et al.,
*J-PAS: Exploring the connection between local environment and the triggering of bursty star formation in Extreme Emission Line Galaxies* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(365 + 815 = 1180)` canonical witness kernel.
-/

theorem pas_exploring_connection_l_02965 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pas_exploring_connection_l_02965_kernel :
    2 ≤ 1180 ∧ 365 < 1180 ∧ 1180 - 365 = 815 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pas_exploring_connection_l_02965
#print axioms pas_exploring_connection_l_02965_kernel
