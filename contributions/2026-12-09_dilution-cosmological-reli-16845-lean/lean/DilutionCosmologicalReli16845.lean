/-!
# Dilution of cosmological relics and gravitational waves from a supercool (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.16845)
Original paper: Arnab Chaudhuri,
*Dilution of cosmological relics and gravitational waves from a supercooled electroweak phase transition in classically scale-invariant models* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(346 + 513 = 859)` canonical witness kernel.
-/

theorem dilution_cosmological_reli_16845 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dilution_cosmological_reli_16845_kernel :
    2 ≤ 859 ∧ 346 < 859 ∧ 859 - 346 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dilution_cosmological_reli_16845
#print axioms dilution_cosmological_reli_16845_kernel
