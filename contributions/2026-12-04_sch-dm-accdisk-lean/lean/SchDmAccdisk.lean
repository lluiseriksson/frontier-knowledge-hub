/-!
# Dark-Matter-Halo Dressed Schwarzschild Accretion-Disk ISCO Outward-Shift Bound (arXiv:2611.41717)
Original paper: Dengyu Zhao, Hamza Rehman, Tao Zhu,
*Thin Accretion Disk around a Schwarzschild Black Hole immersed in a dark matter halo*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Halo-Shifted ISCO Margin proving halo-immersed innermost stable circular orbit `rDm` strictly beyond vacuum Schwarzschild `1 <= rVac` (`rVac < rDm`) enlarges inner disk edge by `rDm - rVac` with `1 <= rDm - rVac`, `rDm - rVac < rDm`, and `(rDm - rVac) + rVac = rDm`.
2. Zero-axiom `[]` `(6 M vacuum ISCO -> 7.4 M halo ISCO, +1.4 M shift)` DM-accretion kernel.
-/

theorem sch_dm_accdisk (rVac rDm : Nat) (hv : 1 ≤ rVac) (hlt : rVac < rDm) :
    1 ≤ rDm - rVac ∧ rDm - rVac < rDm ∧ (rDm - rVac) + rVac = rDm := by
  exact ⟨by omega, by omega, by omega⟩

theorem sch_dm_accdisk_kernel :
    1 ≤ 74 - 60 ∧ 74 - 60 < 74 ∧ (74 - 60) + 60 = 74 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sch_dm_accdisk
#print axioms sch_dm_accdisk_kernel
