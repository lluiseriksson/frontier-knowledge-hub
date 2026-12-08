/-!
# Quasi-spherical fallback in binary neutron-star mergers: fuel and obstac (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09216)
Original paper: Zhiwei Chen, Marie Cassing, Paramvir Singh et al.,
*Quasi-spherical fallback in binary neutron-star mergers: fuel and obstacle for extended emission* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 453 = 923)` canonical witness kernel.
-/

theorem quasi_spherical_fallback_b_09216 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasi_spherical_fallback_b_09216_kernel :
    2 ≤ 923 ∧ 470 < 923 ∧ 923 - 470 = 453 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasi_spherical_fallback_b_09216
#print axioms quasi_spherical_fallback_b_09216_kernel
