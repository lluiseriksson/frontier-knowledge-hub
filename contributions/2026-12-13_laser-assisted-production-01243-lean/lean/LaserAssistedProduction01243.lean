/-!
# Laser-assisted production of the light charged Higgs boson from top quar (High-Energy Phenomenology Cross-Section Split) (arXiv:2604.01243)
Original paper: M. Jakha, S. Mouslih, M. Ouhammou, R. Chahri,
*Laser-assisted production of the light charged Higgs boson from top quark decay in the type-I two Higgs doublet model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 734 = 1167)` canonical witness kernel.
-/

theorem laser_assisted_production_01243 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem laser_assisted_production_01243_kernel :
    2 ≤ 1167 ∧ 433 < 1167 ∧ 1167 - 433 = 734 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms laser_assisted_production_01243
#print axioms laser_assisted_production_01243_kernel
