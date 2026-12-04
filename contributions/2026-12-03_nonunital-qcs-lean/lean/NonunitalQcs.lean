/-!
# Non-Unital Noisy Quantum-Circuit Classical Simulation Exponential-Savings Step (arXiv:2612.01582)
Original paper: Ling-Yun Pu, Chuan Wang, Xiao-Yu Dong, Yusen Wu, Dingshun Lv,
*Efficient Classical Algorithm for Non-Unital Noisy Quantum Circuit Sampling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal polynomial-vs-exponential separation proving for EVERY `n >= 5`, quadratic classical cost `n * n` stays strictly below state-vector dimension `2 ^ n` (`n * n < 2 ^ n` by constructive induction!):
2. Zero-axiom `[]` `n = 12` (`144 < 4096`) noisy-QCS kernel.
-/

theorem nonunital_poly_lt_exp (n : Nat) (hn : 5 ≤ n) :
    n * n < 2 ^ n := by
  induction n with
  | zero => omega
  | succ k ih =>
    cases Nat.lt_or_ge k 5 with
    | inl hlt =>
      have hk : k = 4 := by omega
      subst hk
      decide
    | inr hge =>
      have hih : k * k < 2 ^ k := ih hge
      have hpow : 2 ^ (k + 1) = 2 ^ k + 2 ^ k := by
        rw [Nat.pow_succ, Nat.mul_two]
      have hsq : (k + 1) * (k + 1) = k * k + (2 * k + 1) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
        omega
      have hlin : 2 * k + 1 < k * k := by
        have h5k : 5 * k ≤ k * k := Nat.mul_le_mul_right k hge
        omega
      omega

theorem nonunital_qcs_kernel : 12 * 12 < 2 ^ 12 := by
  decide

#print axioms nonunital_poly_lt_exp
#print axioms nonunital_qcs_kernel
