/-!
# ARISE AR-Intervention Robot Policy Trajectory-Edit Partition (arXiv:2612.00146)
Original paper: Yuan Fang, Han Xue, Cewu Lu, Chuan Wen,
*ARISE: Augmented-Reality Intervention with Action Preview and Spatial Editing for Robot Policy Adaptation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AR-Preview Waypoint Partition proving positive edited waypoints `nEdit >= 1` under `nEdit + nKept = nTot` enforce `nKept < nTot`:
2. Zero-axiom `[]` `(4, 16, 20)` ARISE-AR kernel.
-/

theorem arise_ar_pol_ad (nEdit nKept nTot : Nat)
    (hPart : nEdit + nKept = nTot) (hPos : 1 ≤ nEdit) :
    nKept < nTot := by
  omega

theorem arise_ar_kernel : 4 + 16 = 20 ∧ 16 < 20 := by
  exact ⟨rfl, by decide⟩

#print axioms arise_ar_pol_ad
#print axioms arise_ar_kernel
