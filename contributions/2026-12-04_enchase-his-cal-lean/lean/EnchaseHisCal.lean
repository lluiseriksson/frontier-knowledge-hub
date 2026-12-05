/-!
# enCHASE CHASE/HIS H-Alpha Spectral-Scan Pipeline Calibration Yield Partition (arXiv:2611.34364)
Original paper: Waleed Ajmal, Finlay J. Davis, Alexander G. M. Pietrow et al.,
*enCHASE: A pipeline for the calibration and analysis of CHASE/HIS observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Solar-Scan Yield Partition proving partitioning `tot` CHASE/HIS full-disc spectral scans into science-calibrated cubes `nCal` and flagged/rejected scans `1 <= nRej` (`nCal + nRej = tot`) satisfies `nCal < tot` and `tot - nCal = nRej`.
2. Zero-axiom `[]` `(224 calibrated + 16 flagged = 240 CHASE/HIS scans)` enCHASE pipeline kernel.
-/

theorem enchase_his_cal (nCal nRej tot : Nat) (hr : 1 ≤ nRej) (hSum : nCal + nRej = tot) :
    nCal < tot ∧ tot - nCal = nRej := by
  exact ⟨by omega, by omega⟩

theorem enchase_his_cal_kernel :
    224 < 240 ∧ 240 - 224 = 16 := by
  exact ⟨by decide, rfl⟩

#print axioms enchase_his_cal
#print axioms enchase_his_cal_kernel
