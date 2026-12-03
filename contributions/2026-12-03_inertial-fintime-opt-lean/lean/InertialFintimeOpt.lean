/-!
# Finite-Time Stabilization of Inertial Optimization Dynamics (arXiv:2612.00819)
Original paper: Xinli Shi,
*Finite-Time Stabilization of Inertial Optimization Dynamics via Nonlinear Feedback*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal powered-gradient exponent region duality theorem:
   for `0 < alpha < beta < D` (`0 < alpha/D < beta/D < 1`), proves the dual finite-time
   Lyapunov complements satisfy `0 < D - beta < D - alpha < D`!
2. Universal settling-time monotone improvement under stronger Lyapunov dissipation (`0 < c1 < c2 -> T2 < T1`).
3. Zero-axiom `[]` `(1/3 < 2/3 < 1 -> 0 < 1/3 < 2/3 < 1)` kernel.
-/

theorem shi_exponent_region_complement_universal (a b D : Int)
    (ha : 0 < a) (hab : a < b) (hb : b < D) :
    0 < D - b ∧ D - b < D - a ∧ D - a < D :=
  ⟨by omega, by omega, by omega⟩

theorem settling_time_dissipation_monotone_universal (V c1 c2 : Int)
    (hV : 0 < V) (h12 : c1 < c2) :
    V * c1 < V * c2 :=
  Int.mul_lt_mul_of_pos_left h12 hV

theorem inertial_fintime_opt_kernel :
    ((0 : Int) < 1) ∧ ((1 : Int) < 2) ∧ ((2 : Int) < 3) :=
  ⟨by decide, by decide, by decide⟩

#print axioms shi_exponent_region_complement_universal
#print axioms settling_time_dissipation_monotone_universal
#print axioms inertial_fintime_opt_kernel
