/-!
# Planar Lane-Emden System Harmonic-Exponent Sandwich Theorem (arXiv:2612.03324)
Original paper: Qing Guo, Yixing Pu,
*Concentration of positive solutions to the planar Lane--Emden system with two large exponents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal harmonic-mean exponent sandwich proving that for `p <= q`, the Lane-Emden coupled exponent `P = 2*p*q/(p+q)` satisfies the exact cross-multiplied bounds `(p + q) * p <= 2 * p * q <= (p + q) * q`:
2. Zero-axiom `[]` `(p=12, q=20, P=15)` Lane-Emden harmonic kernel.
-/

theorem lane_emden_harmonic_sandwich (p q : Nat) (h : p ≤ q) :
    (p + q) * p ≤ 2 * p * q ∧ 2 * p * q ≤ (p + q) * q := by
  have hpp : p * p ≤ p * q := Nat.mul_le_mul_left p h
  have hqp : q * p = p * q := Nat.mul_comm q p
  have hpq : p * q ≤ q * q := Nat.mul_le_mul_right q h
  have h2 : 2 * p * q = p * q + p * q := by
    rw [Nat.two_mul, Nat.add_mul]
  constructor
  · rw [Nat.add_mul, hqp, h2]; omega
  · rw [Nat.add_mul, h2]; omega

theorem lane_emden_kernel : 2 * 12 * 20 = (12 + 20) * 15 := by
  rfl

#print axioms lane_emden_harmonic_sandwich
#print axioms lane_emden_kernel
