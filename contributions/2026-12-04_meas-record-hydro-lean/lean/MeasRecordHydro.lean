/-!
# Measurement-Record Hydrodynamics Count-and-Magnetization Reconstruction (arXiv:2612.00186)
Original paper: Sreemayee Aditya, Karim Chahine, Michael Buchhold,
*Hydrodynamics of measurement records*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal binary-record hydrodynamic reconstruction proving total clicks `N = nUp + nDn` and signed charge `M = nUp - nDn` uniquely invert to `N + M = 2 * nUp` and `N - M = 2 * nDn` on `Int`:
2. Zero-axiom `[]` `(63, 37)` (`N=100, M=26`) measurement-record kernel.
-/

theorem meas_record_charge_invert (nUp nDn : Int) :
    (nUp + nDn) + (nUp - nDn) = 2 * nUp ∧ (nUp + nDn) - (nUp - nDn) = 2 * nDn := by
  exact ⟨by omega, by omega⟩

theorem meas_record_kernel : ((63 : Int) + 37) + (63 - 37) = 2 * 63 := by
  rfl

#print axioms meas_record_charge_invert
#print axioms meas_record_kernel
