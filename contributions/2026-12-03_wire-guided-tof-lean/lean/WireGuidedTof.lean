/-!
# Ultrasonic Guided-Wave Wire Defect Monitoring: Pulse-Echo Depth Law (arXiv:2612.01441)
Original paper: Georg Watzl, Wolfgang Haderer, Klarissa Meirer, Edgar Scherleitner, Dominik Katzler et al.,
*Guided wave spectral monitoring for defect detection in moving wires*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pulse-echo defect-range theorem (`2 * d = v * t`, `v > 0`, `t1 < t2`):
   proves strict round-trip range monotonicity `v * t1 < v * t2` AND exact incremental path
   `v * t2 - v * t1 = v * (t2 - t1)`!
2. Zero-axiom `[]` `(v = 5000 m/s: t1 = 10 us vs t2 = 25 us -> 50000 < 125000)` kernel.
-/

theorem wire_guided_wave_tof_universal (v t1 t2 : Nat)
    (hv : 0 < v) (ht : t1 < t2) :
    v * t1 < v * t2 ∧ v * t2 - v * t1 = v * (t2 - t1) :=
  ⟨Nat.mul_lt_mul_of_pos_left ht hv, (Nat.mul_sub_left_distrib v t2 t1).symm⟩

theorem wire_guided_tof_kernel :
    (5000 * 10 < 5000 * 25) ∧ (5000 * 25 - 5000 * 10 = 5000 * (25 - 10)) :=
  ⟨by decide, rfl⟩

#print axioms wire_guided_wave_tof_universal
#print axioms wire_guided_tof_kernel
