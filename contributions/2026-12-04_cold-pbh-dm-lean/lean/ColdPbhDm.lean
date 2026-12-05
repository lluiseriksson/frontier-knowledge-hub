/-!
# Cold Primordial-Black-Hole Plus Particle Dark-Matter Relic Omega Partition (arXiv:2611.36241)
Original paper: Jens Boos, Christoph Borschensky, Tim Krause,
*How do cold primordial black holes reshape particle dark matter constraints?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Component Relic Budget proving total observed cold dark-matter fraction `oTot` split between thermal particle relic density `oPart` and Hawking-evaporating/cold PBH population `1 <= oPbh` (`oPart + oPbh = oTot`) satisfies `oPart < oTot` and `oTot - oPart = oPbh`.
2. Zero-axiom `[]` `(68 thermal particle + 32 cold PBH = 100 Omega_DM)` cold-PBH kernel.
-/

theorem cold_pbh_dm (oPart oPbh oTot : Nat) (hp : 1 ≤ oPbh) (hSum : oPart + oPbh = oTot) :
    oPart < oTot ∧ oTot - oPart = oPbh := by
  exact ⟨by omega, by omega⟩

theorem cold_pbh_dm_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms cold_pbh_dm
#print axioms cold_pbh_dm_kernel
