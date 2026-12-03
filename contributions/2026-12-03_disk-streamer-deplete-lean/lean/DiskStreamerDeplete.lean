/-!
# Circumstellar Disk Depletion Despite Streamer Infall: Mass-Balance Criterion (arXiv:2612.04150)
Original paper: Nadine H. Soliman and Philip F. Hopkins,
*Circumstellar Disk Depletion Despite Continued Streamer Infall in Ideal MHD*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal disk mass-continuity depletion-criterion theorem:
   for streamer infall rate `mIn > 0`, stellar accretion rate `mAcc >= 0`, and MHD outflow/wind
   loss `mWind >= 0`, proves net mass change `dM = mIn - (mAcc + mWind)` is strictly negative
   (`dM < 0`, depleting the disk despite active infall!) IF AND ONLY IF `mIn < mAcc + mWind`!
2. Zero-axiom `[]` `(mIn = 2 > 0, mAcc = 3, mWind = 1 -> dM = -2 < 0 net depletion)` kernel.
-/

theorem circumstellar_disk_depletion_iff_universal (mIn mAcc mWind : Int)
    (_hIn : 0 < mIn) :
    mIn - (mAcc + mWind) < 0 ↔ mIn < mAcc + mWind :=
  ⟨fun h => by omega, fun h => by omega⟩

theorem disk_streamer_deplete_kernel :
    ((2 - (3 + 1) : Int) = -2) ∧ ((2 : Int) < 3 + 1) :=
  ⟨rfl, by decide⟩

#print axioms circumstellar_disk_depletion_iff_universal
#print axioms disk_streamer_deplete_kernel
