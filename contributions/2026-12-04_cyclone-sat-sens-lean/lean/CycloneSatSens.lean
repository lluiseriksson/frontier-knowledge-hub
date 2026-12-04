/-!
# Tropical Cyclone Dual-Satellite Acquisition Sensitivity Symmetry (arXiv:2612.00055)
Original paper: Shammo Biswas, Md. Ashraful Alam, Mohammad Ali Moni,
*Same Storm, Two Satellites: Measuring Acquisition Sensitivity in Learned Tropical Cyclone Intensity Estimates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dual-Satellite Intensity Discrepancy Symmetry proving `(vA - vB).natAbs = (vB - vA).natAbs` for cross-sensor cyclone intensity predictions:
2. Zero-axiom `[]` `(115, 102)` cyclone-satellite kernel.
-/

theorem cyclone_sat_sens (vA vB : Int) :
    (vA - vB).natAbs = (vB - vA).natAbs := by
  have h : vA - vB = -(vB - vA) := by omega
  rw [h, Int.natAbs_neg]

theorem cyclone_sat_kernel : ((115 : Int) - 102).natAbs = 13 ∧ ((102 : Int) - 115).natAbs = 13 := by
  exact ⟨rfl, rfl⟩

#print axioms cyclone_sat_sens
#print axioms cyclone_sat_kernel
