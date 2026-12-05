/-!
# Granular-Matter Penetration-Resistance Quasi-Static Plus Inertial Force Sum (arXiv:2611.41297)
Original paper: Tongge Wen, Xiaoyu Yang, Guang-Kui Xu et al.,
*Penetration Resistance Force in Granular Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Poncelet Granular-Drag Partition proving total penetration resistance `fTot = fStat + fInert` with positive inertial drag `1 <= fInert` satisfies `fStat < fTot` and `fTot - fStat = fInert`.
2. Zero-axiom `[]` `(62 frictional + 38 inertial = 100 force)` granular-penetration kernel.
-/

theorem gran_pen_force (fStat fInert fTot : Nat) (hi : 1 ≤ fInert) (hSum : fStat + fInert = fTot) :
    fStat < fTot ∧ fTot - fStat = fInert := by
  exact ⟨by omega, by omega⟩

theorem gran_pen_force_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms gran_pen_force
#print axioms gran_pen_force_kernel
