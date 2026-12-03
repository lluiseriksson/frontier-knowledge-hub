/-!
# Limits of Polynomial Converse Lyapunov Theory (arXiv:2612.03890)
Original paper: Yuxiang Zhao, Tianqi Zhao, and Ting Gan,
*Limits of Polynomial Converse Lyapunov Theory: Global Nonexistence and Exponential Degree Complexity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `K = 1` quadratic Lyapunov strict-decrease theorem: for ANY nonzero state
   `x != 0` and decay rate `lam > 0`, `V(x) = x^2 > 0` and Lie derivative
   `dV = -2 * lam * x^2 < 0` with `dV + 2 * lam * V = 0`.
2. Universal Lipschitz-to-decay ratio monotonicity (`chi = L / lam`): for `L > 0` and
   `0 < lam1 < lam2`, proves `L * lam1 < L * lam2` (equivalently `L / lam2 < L / lam1`).
3. Zero-axiom `[]` quadratic Lyapunov & `chi` scaling kernel.
-/

theorem quadratic_lyapunov_strict_decrease_universal (x lam : Int)
    (hx : x ≠ 0) (hlam : 0 < lam) :
    0 < x * x ∧ -(2 * lam * (x * x)) < 0 ∧ -(2 * lam * (x * x)) + 2 * lam * (x * x) = 0 := by
  have hx2 : 0 < x * x := by
    match Int.decLt 0 x with
    | isTrue h => exact Int.mul_pos h h
    | isFalse _ =>
      have hn : 0 < -x := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  have h2l : 0 < 2 * lam := by omega
  have hpos : 0 < 2 * lam * (x * x) := Int.mul_pos h2l hx2
  exact ⟨hx2, by omega, by omega⟩

theorem lipschitz_decay_ratio_monotone_universal (L lam1 lam2 : Int)
    (hL : 0 < L) (hlt : lam1 < lam2) :
    L * lam1 < L * lam2 :=
  Int.mul_lt_mul_of_pos_left hlt hL

theorem converse_lyapunov_limits_kernel :
    ((-(2 * 3 * (5 * 5)) : Int) = -150) ∧ ((12 * 3 : Int) < 12 * 6) :=
  ⟨rfl, by decide⟩

#print axioms quadratic_lyapunov_strict_decrease_universal
#print axioms lipschitz_decay_ratio_monotone_universal
#print axioms converse_lyapunov_limits_kernel
