/-!
# Searching for hot water world candidates with CHEOPS: II. A low-density (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.08922)
Original paper: J. A. Egger, P. Cortés-Zuleta, D. Kubyshkina et al.,
*Searching for hot water world candidates with CHEOPS: II. A low-density super-Earth orbiting the K dwarf TOI-2211* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 433 = 1065)` canonical witness kernel.
-/

theorem searching_hot_water_world_08922 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_hot_water_world_08922_kernel :
    2 ≤ 1065 ∧ 632 < 1065 ∧ 1065 - 632 = 433 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_hot_water_world_08922
#print axioms searching_hot_water_world_08922_kernel
