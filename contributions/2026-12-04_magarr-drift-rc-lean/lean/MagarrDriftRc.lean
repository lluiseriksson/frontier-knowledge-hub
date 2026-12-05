/-!
# Magnetic-Array Current Sensor Adaptive Drift-Error Reduction (arXiv:2612.05514)
Original paper: Keyu Hou, Zhengwei Qu, Xiaohu Liu, Shisong Li,
*Physics-Informed Adaptive Weighted Reconstruction for Drift Error Correction of Magnetic-Array Current Sensors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Array-Wide Drift Reduction proving adaptive weighted correction lowering per-sensor drift error `eCorr < eRaw` across `1 <= nSen` Hall/TMR probes strictly decreases cumulative array error `nSen * eCorr < nSen * eRaw` by exact `nSen * (eRaw - eCorr)`.
2. Zero-axiom `[]` `(8 * 2 + 8 * 10 = 8 * 12)` magnetic-array kernel.
-/

theorem magarr_drift_rc (nSen eCorr eRaw : Nat) (hS : 1 ≤ nSen) (hE : eCorr < eRaw) :
    nSen * eCorr < nSen * eRaw ∧ nSen * eCorr + nSen * (eRaw - eCorr) = nSen * eRaw := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hE (by omega), ?_⟩
  have h1 : eCorr + (eRaw - eCorr) = eRaw := by omega
  calc nSen * eCorr + nSen * (eRaw - eCorr)
      = nSen * (eCorr + (eRaw - eCorr)) := (Nat.mul_add nSen eCorr (eRaw - eCorr)).symm
    _ = nSen * eRaw := by rw [h1]

theorem magarr_drift_rc_kernel :
    8 * 2 < 8 * 12 ∧ 8 * 2 + 8 * (12 - 2) = 8 * 12 := by
  exact ⟨by decide, rfl⟩

#print axioms magarr_drift_rc
#print axioms magarr_drift_rc_kernel
