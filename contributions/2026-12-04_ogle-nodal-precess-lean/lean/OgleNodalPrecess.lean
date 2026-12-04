/-!
# OGLE-BLG-ECL-275974 Nodal-Precession Eclipse O-C Timing Recovery (arXiv:2612.00341)
Original paper: Ronald Mennickent, Gojko Djurašević, Jelena Petrović, Igor Soszyński,
*Testing nodal disk precession with eclipse timings and profile variability in OGLE-BLG-ECL-275974*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal signed `O - C` eclipse-timing identity proving `tCalc + (tObs - tCalc) = tObs` and sign reversal `-(tObs - tCalc) = tCalc - tObs` on `Int`:
2. Zero-axiom `[]` `(2459814, 2459829, -15)` OGLE-eclipse kernel.
-/

theorem ogle_oc_timing_recovery (tObs tCalc : Int) :
    tCalc + (tObs - tCalc) = tObs ∧ -(tObs - tCalc) = tCalc - tObs := by
  exact ⟨by omega, by omega⟩

theorem ogle_oc_kernel : (2459829 : Int) + (2459814 - 2459829) = 2459814 := by
  rfl

#print axioms ogle_oc_timing_recovery
#print axioms ogle_oc_kernel
