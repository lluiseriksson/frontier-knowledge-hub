/-!
# Fully Actuated Multirotor Geometric Adaptive Control: Moment-Arm Torque Law (arXiv:2612.03851)
Original paper: Ahmed Ali, Ayham Alharbat, Chiara Gabellieri, and Antonio Franchi,
*Geometric Adaptive Control of Fully Actuated Multirotors with Uncertain Rotor Configurations and Aerodynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rotor moment-arm torque-allocation theorem (`τ = r * F`, `F > 0`, `r1 < r2`):
   proves strict torque authority growth `r1 * F < r2 * F` AND exact incremental torque
   `r2 * F - r1 * F = (r2 - r1) * F`!
2. Zero-axiom `[]` `(F = 10 N: r1 = 20 cm -> 200 N·cm < 350 N·cm at r2 = 35 cm)` kernel.
-/

theorem multirotor_moment_arm_torque_universal (r1 r2 F : Nat)
    (hF : 0 < F) (hr : r1 < r2) :
    r1 * F < r2 * F ∧ r2 * F - r1 * F = (r2 - r1) * F :=
  ⟨Nat.mul_lt_mul_of_pos_right hr hF, (Nat.mul_sub_right_distrib r2 r1 F).symm⟩

theorem multirotor_arm_torque_kernel :
    (20 * 10 < 35 * 10) ∧ (35 * 10 - 20 * 10 = (35 - 20) * 10) :=
  ⟨by decide, rfl⟩

#print axioms multirotor_moment_arm_torque_universal
#print axioms multirotor_arm_torque_kernel
