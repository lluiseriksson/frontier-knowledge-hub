/-!
# Continuous-Wave Superconducting X-Ray Free-Electron Laser (`LCLS-II`): Repetition-Rate Scaling (arXiv:2612.02644)
Original paper: Y. Ding, S. Aderhold, G. Adhikari, C. Adolphsen, L. Alsberg, and A. Benwell,
*First continuous-wave superconducting accelerator-based X-ray free-electron laser*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CW-XFEL pulse-flux throughput theorem (`N = f * T`):
   for positive run time `T > 0` and ramped repetition rates `0 < f1 < f2`, proves strict pulse
   yield gain `0 < f1 * T < f2 * T` AND exact additive exposure `(T1 + T2) * f2 = T1 * f2 + T2 * f2`!
2. Zero-axiom `[]` `(f1 = 1000 Hz < f2 = 100000 Hz, T = 10 s -> 10000 < 1000000 pulses)` kernel.
-/

theorem cw_xfel_pulse_throughput_universal (f1 f2 T T1 T2 : Nat)
    (hf1 : 0 < f1) (hramp : f1 < f2) (hT : 0 < T) :
    0 < f1 * T ∧ f1 * T < f2 * T ∧ (T1 + T2) * f2 = T1 * f2 + T2 * f2 :=
  ⟨Nat.mul_pos hf1 hT, Nat.mul_lt_mul_of_pos_right hramp hT, Nat.add_mul T1 T2 f2⟩

theorem cw_xfel_rep_kernel :
    (1000 * 10 < 100000 * 10) ∧ (100000 / 1000 = 100) :=
  ⟨by decide, rfl⟩

#print axioms cw_xfel_pulse_throughput_universal
#print axioms cw_xfel_rep_kernel
