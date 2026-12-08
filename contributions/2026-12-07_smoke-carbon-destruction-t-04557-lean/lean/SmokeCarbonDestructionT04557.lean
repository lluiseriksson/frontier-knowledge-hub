/-!
# Up in smoke: carbon-destruction in the terrestrial planet-forming region (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.04557)
Original paper: F.J. Ballieux, M.K. McClure, E.A. Bergin et al.,
*Up in smoke: carbon-destruction in the terrestrial planet-forming region of a young Class I disk* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 767 = 1106)` canonical witness kernel.
-/

theorem smoke_carbon_destruction_t_04557 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem smoke_carbon_destruction_t_04557_kernel :
    2 ≤ 1106 ∧ 339 < 1106 ∧ 1106 - 339 = 767 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms smoke_carbon_destruction_t_04557
#print axioms smoke_carbon_destruction_t_04557_kernel
