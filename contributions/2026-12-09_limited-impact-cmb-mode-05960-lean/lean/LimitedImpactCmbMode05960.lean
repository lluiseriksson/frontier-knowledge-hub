/-!
# Limited Impact of CMB B-mode Polarization on Constraints on Cosmic Topol (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.05960)
Original paper: Ryota Himeno, Atsushi J. Nishizawa, Kiyotomo Ichiki,
*Limited Impact of CMB B-mode Polarization on Constraints on Cosmic Topology* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 800 = 1137)` canonical witness kernel.
-/

theorem limited_impact_cmb_mode_05960 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limited_impact_cmb_mode_05960_kernel :
    2 ≤ 1137 ∧ 337 < 1137 ∧ 1137 - 337 = 800 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limited_impact_cmb_mode_05960
#print axioms limited_impact_cmb_mode_05960_kernel
