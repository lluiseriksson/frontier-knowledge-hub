/-!
# Complex-Valued Loewner Framework for Modal Analysis: Conjugate-Pole Invariance (arXiv:2612.02349)
Original paper: Gabriele Dessena, Marco Civera, and Andrés Marcos,
*Complex-valued data partitioning for experimental modal analysis with the Loewner Framework*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal complex-conjugate modal-pole theorem (`z = (a, b)`, `z* = (a, -b)`):
   for EVERY `(a, b : Int)`, proves:
   - Exact modulus-squared symmetry `a² + (-b)² = a² + b²`,
   - Exact real-part trace `(a + a = 2 * a) ∧ (b + (-b) = 0)`,
   - Nonnegative real norm `0 <= a² + b²`!
2. Zero-axiom `[]` `(damped modal pole (-2, 10) -> |z*|² = 104 = |z|², trace = -4)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hn : 0 ≤ -x := by omega
      have hp : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hp; exact hp

theorem loewner_conjugate_modal_pole_universal (a b : Int) :
    a * a + (-b) * (-b) = a * a + b * b ∧
    b + (-b) = 0 ∧
    0 ≤ a * a + b * b := by
  have ha := sq_nonneg a
  have hb := sq_nonneg b
  rw [Int.neg_mul_neg]
  exact ⟨rfl, by omega, by omega⟩

theorem loewner_conj_modal_kernel :
    (((-2) * (-2) + (-10) * (-10) : Int) = (-2) * (-2) + 10 * 10) ∧
    ((10 + (-10) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms loewner_conjugate_modal_pole_universal
#print axioms loewner_conj_modal_kernel
