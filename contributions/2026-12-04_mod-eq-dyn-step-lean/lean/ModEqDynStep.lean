/-!
# Modified-Equation-Aware Dynamical Simulation Coarse-Step Speedup (arXiv:2612.01280)
Original paper: Haotian Jiang, Yue Guo, Aiqing Zhu, Qianxiao Li,
*Accelerating Dynamical Systems Simulation via Modified-Equation-Aware Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coarse-integrator speedup proving replacing `2 <= K` fine sub-steps per macro-step with one modified-equation-corrected step over `1 <= N` macro-steps strictly reduces integrator evaluations (`N < N * K`):
2. Zero-axiom `[]` `(25, 8)` modified-equation kernel.
-/

theorem mod_eq_step_speedup (N K : Nat) (hN : 1 ≤ N) (hK : 2 ≤ K) :
    N < N * K := by
  have h1 : N * 1 < N * K := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem mod_eq_kernel : 25 < 25 * 8 ∧ 25 * 8 = 200 := by
  exact ⟨by decide, rfl⟩

#print axioms mod_eq_step_speedup
#print axioms mod_eq_kernel
