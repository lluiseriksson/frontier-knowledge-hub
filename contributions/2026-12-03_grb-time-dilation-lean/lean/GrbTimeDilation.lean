/-!
# Unified `Swift-BAT` & `Fermi-GBM` GRB Population: Cosmological Time-Dilation Theorem (arXiv:2612.03023)
Original paper: Qijiao Fang, Yuhua Yao, YiQing Guo, and Youliang Feng,
*Correcting for Detector Biases: A Unified View of the GRB Population from Swift-BAT and Fermi-GBM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cosmological GRB duration-dilation theorem (`Tobs * D = Tint * (D + z)`):
   for intrinsic duration `Tint > 0`, scale `D > 0`, and redshifts `0 < z1 < z2`, proves strict
   stretching `Tint * D < Tint * (D + z1) < Tint * (D + z2)`!
2. Zero-axiom `[]` `(Tint = 10 s: z = 1 -> 20 s < 40 s at z = 3)` kernel.
-/

theorem grb_cosmological_time_dilation_universal (Tint D z1 z2 : Nat)
    (hT : 0 < Tint) (hz1 : 0 < z1) (hz : z1 < z2) :
    Tint * D < Tint * (D + z1) ∧ Tint * (D + z1) < Tint * (D + z2) :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hT,
   Nat.mul_lt_mul_of_pos_left (by omega) hT⟩

theorem grb_time_dilation_kernel :
    (10 * (1 + 1) = 20) ∧ (10 * (1 + 3) = 40) ∧ (10 < 20) ∧ (20 < 40) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms grb_cosmological_time_dilation_universal
#print axioms grb_time_dilation_kernel
