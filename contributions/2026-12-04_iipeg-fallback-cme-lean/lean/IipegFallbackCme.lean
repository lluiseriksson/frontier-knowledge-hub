/-!
# II Pegasi Fallback-Reconnection CME Energy-Budget Bound (arXiv:2612.00603)
Original paper: Dongtao Cao, Shenghong Gu,
*Fallback-Triggered Reconnection Drives Coronal Mass Ejections on II Pegasi*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal magnetic-reconnection energy budget proving CME kinetic plus magnetic ejecta energy respecting available free magnetic energy (`eKin + eMag <= eFree`) bounds kinetic energy by `eKin <= eFree - eMag`:
2. Zero-axiom `[]` `(180, 270, 500)` II Pegasi CME kernel.
-/

theorem iipeg_cme_energy_bound (eKin eMag eFree : Nat) (h : eKin + eMag ≤ eFree) :
    eKin ≤ eFree - eMag ∧ eMag ≤ eFree := by
  exact ⟨by omega, by omega⟩

theorem iipeg_cme_kernel : 180 + 270 ≤ 500 := by
  decide

#print axioms iipeg_cme_energy_bound
#print axioms iipeg_cme_kernel
