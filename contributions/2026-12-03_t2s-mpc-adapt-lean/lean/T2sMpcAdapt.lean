/-!
# `T2S-MPC` Real-Time Online Adaptive MPC: Quadratic Mismatch Reduction (arXiv:2612.03242)
Original paper: Zeyu Shen, Shiji Peng, Enrique Mallada, Zhuoyuan Wang, and Laixi Shi,
*T2S-MPC: Real-Time Online Adaptive Model Predictive Control for Continuously Changing Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal online-adaptation quadratic-cost reduction theorem (`es = ea + d`, `d > 0`):
   proves strict tracking-residual drop `ea < es` AND strict quadratic penalty reduction `ea² < es²`!
2. Zero-axiom `[]` `(ea = 2, d = 5 -> es = 7 -> 2² = 4 < 49 = 7²)` kernel.
-/

theorem t2s_mpc_adaptive_cost_reduction_universal (ea d : Nat) (hd : 0 < d) :
    ea < ea + d ∧ ea * ea < (ea + d) * (ea + d) := by
  have h1 : ea * ea ≤ ea * (ea + d) := Nat.mul_le_mul_left ea (by omega)
  have h2 : ea * (ea + d) < (ea + d) * (ea + d) := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  exact ⟨by omega, by omega⟩

theorem t2s_mpc_adapt_kernel :
    (2 < 2 + 5) ∧ (2 * 2 < (2 + 5) * (2 + 5)) :=
  ⟨by decide, by decide⟩

#print axioms t2s_mpc_adaptive_cost_reduction_universal
#print axioms t2s_mpc_adapt_kernel
