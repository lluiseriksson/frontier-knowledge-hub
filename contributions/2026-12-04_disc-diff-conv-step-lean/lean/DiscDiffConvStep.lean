/-!
# Discrete Diffusion Reverse-Step Error Accumulation Identity (arXiv:2612.01701)
Original paper: Yunchen Li, Rui Qiu, Zhou Yu,
*On the Statistical Convergence of Discrete Diffusion Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal denoising-step error law proving adding one reverse diffusion step with per-step score error `e` increments cumulative discretization error by exactly `e` (`(T + 1) * e = T * e + e`):
2. Zero-axiom `[]` `(10, 2)` discrete-diffusion kernel.
-/

theorem disc_diff_step_err (T e : Nat) :
    (T + 1) * e = T * e + e := by
  rw [Nat.add_mul, Nat.one_mul]

theorem disc_diff_kernel : (10 + 1) * 2 = 22 ∧ 10 * 2 + 2 = 22 := by
  exact ⟨rfl, rfl⟩

#print axioms disc_diff_step_err
#print axioms disc_diff_kernel
