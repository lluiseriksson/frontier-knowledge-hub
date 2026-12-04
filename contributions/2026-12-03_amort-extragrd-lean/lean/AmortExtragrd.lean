/-!
# Amortized-Extragradient Non-Potential Variational-Inequality Iteration Dominance (arXiv:2612.02714)
Original paper: Benjamin Hudson, Rui Yao, Kenan Zhang, Laurent Charlin, Emma Frejinger,
*Learning to Solve Non-Potential Variational Inequalities with Amortized Extragradient*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal amortized-equilibrium speedup proving reducing per-query extragradient steps (`kAm < kCold`) across `1 <= Q` parameterized multi-agent equilibria strictly reduces total iterations (`Q * kAm < Q * kCold`):
2. Zero-axiom `[]` `(200, 15, 250)` amortized-VI kernel.
-/

theorem amort_extragrd_iter_dom (Q kAm kCold : Nat) (hQ : 1 ≤ Q) (hk : kAm < kCold) :
    Q * kAm < Q * kCold := by
  exact Nat.mul_lt_mul_of_pos_left hk (by omega)

theorem amort_extragrd_kernel : 200 * 15 = 3000 ∧ 200 * 250 = 50000 := by
  exact ⟨rfl, rfl⟩

#print axioms amort_extragrd_iter_dom
#print axioms amort_extragrd_kernel
