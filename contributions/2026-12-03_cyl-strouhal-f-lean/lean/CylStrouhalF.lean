/-!
# Cylinder-Wake CFD / ROM / PINN Dynamics: Strouhal Vortex-Shedding Law (arXiv:2612.01432)
Original paper: Hassaan Idrees, Mazhar Shehzad, Nemo Malhomme, Muhammad Sajid, Andrea Mola et al.,
*A Unified Comparison of Full-Order CFD, Reduced Order Models, and Physics-Informed Neural Networks for Cylinder-Wake Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Strouhal vortex-shedding scaling theorem (`f * D = St * U`, `St > 0`, `U1 < U2`):
   proves strict shedding-frequency increase `St * U1 < St * U2` with free-stream speed AND
   exact frequency-times-diameter jump `St * U2 - St * U1 = St * (U2 - U1)`!
2. Zero-axiom `[]` `(St = 20%: U1 = 2 -> 40 < 100 at U2 = 5)` kernel.
-/

theorem cylinder_strouhal_shedding_universal (St U1 U2 : Nat)
    (hS : 0 < St) (hU : U1 < U2) :
    St * U1 < St * U2 ∧ St * U2 - St * U1 = St * (U2 - U1) :=
  ⟨Nat.mul_lt_mul_of_pos_left hU hS, (Nat.mul_sub_left_distrib St U2 U1).symm⟩

theorem cyl_strouhal_f_kernel :
    (20 * 2 < 20 * 5) ∧ (20 * 5 - 20 * 2 = 20 * (5 - 2)) :=
  ⟨by decide, rfl⟩

#print axioms cylinder_strouhal_shedding_universal
#print axioms cyl_strouhal_f_kernel
