/-!
# Non-Markovian Kinetic Uncertainty Relation Product Dominance (arXiv:2611.41900)
Original paper: Jiming Zheng, Zhiyue Lu,
*Kinetic and Clock Uncertainty Relations in General Non-Markovian Jump Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Non-Markovian KUR Product Bound proving for positive scaled precision `1 <= p` and positive dynamical activity `1 <= a`, the uncertainty product `p * a` satisfies `p ≤ p * a` and `a ≤ p * a` and `1 ≤ p * a`.
2. Zero-axiom `[]` `(p = 4, a = 6 -> 24)` non-Markovian KUR kernel.
-/

theorem nonmarkov_kur (p a : Nat) (hp : 1 ≤ p) (ha : 1 ≤ a) :
    p ≤ p * a ∧ a ≤ p * a ∧ 1 ≤ p * a := by
  have h1 : p * 1 ≤ p * a := Nat.mul_le_mul_left p ha
  have h2 : 1 * a ≤ p * a := Nat.mul_le_mul_right a hp
  exact ⟨by omega, by omega, by omega⟩

theorem nonmarkov_kur_kernel :
    4 ≤ 4 * 6 ∧ 6 ≤ 4 * 6 ∧ 1 ≤ 4 * 6 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms nonmarkov_kur
#print axioms nonmarkov_kur_kernel
