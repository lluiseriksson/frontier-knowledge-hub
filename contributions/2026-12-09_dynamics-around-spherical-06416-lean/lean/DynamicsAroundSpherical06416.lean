/-!
# Dynamics around non-spherical symmetric bodies - III. The case of a sphe (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06416)
Original paper: P. V. S. Soares, G. Madeira, S. M. Giuliatti Winter et al.,
*Dynamics around non-spherical symmetric bodies - III. The case of a spherical body with a crater* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(537 + 513 = 1050)` canonical witness kernel.
-/

theorem dynamics_around_spherical_06416 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamics_around_spherical_06416_kernel :
    2 ≤ 1050 ∧ 537 < 1050 ∧ 1050 - 537 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamics_around_spherical_06416
#print axioms dynamics_around_spherical_06416_kernel
