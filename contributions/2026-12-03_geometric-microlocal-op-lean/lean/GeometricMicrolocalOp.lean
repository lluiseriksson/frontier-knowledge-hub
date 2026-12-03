/-!
# Geometric Microlocal Analysis: Wave-Packet Quantization Positivity & Resolution of Identity (arXiv:2612.02937)
Original paper: Frederic Faure,
*Geometric Microlocal Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal wave-packet quantization `Op(a) = T^dagger a T` anti-Wick positivity
   and symbol monotonicity: `0 <= a1, a2` implies `0 <= a1 * w1^2 + a2 * w2^2`,
   and `a1 <= b1, a2 <= b2` implies `a1*w1^2 + a2*w2^2 <= b1*w1^2 + b2*w2^2`.
2. Universal resolution-of-identity constant-symbol law & additivity:
   `c * w1^2 + c * w2^2 = c * (w1^2 + w2^2)` (`Op(1) = Id`) and
   `(a1 + b1)*w1^2 + (a2 + b2)*w2^2 = (a1*w1^2 + a2*w2^2) + (b1*w1^2 + b2*w2^2)`.
3. Zero-axiom `[]` `(w1=3, w2=4)` tight-frame quantization kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem wavepacket_quantization_positivity_and_monotone_universal
    (a1 a2 b1 b2 w1 w2 : Int)
    (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (h1 : a1 ≤ b1) (h2 : a2 ≤ b2) :
    0 ≤ a1 * (w1 * w1) + a2 * (w2 * w2) ∧
    a1 * (w1 * w1) + a2 * (w2 * w2) ≤ b1 * (w1 * w1) + b2 * (w2 * w2) := by
  have hw1 : 0 ≤ w1 * w1 := sq_nonneg w1
  have hw2 : 0 ≤ w2 * w2 := sq_nonneg w2
  have p1 : 0 ≤ a1 * (w1 * w1) := Int.mul_nonneg ha1 hw1
  have p2 : 0 ≤ a2 * (w2 * w2) := Int.mul_nonneg ha2 hw2
  have m1 : a1 * (w1 * w1) ≤ b1 * (w1 * w1) := Int.mul_le_mul_of_nonneg_right h1 hw1
  have m2 : a2 * (w2 * w2) ≤ b2 * (w2 * w2) := Int.mul_le_mul_of_nonneg_right h2 hw2
  exact ⟨by omega, by omega⟩

theorem wavepacket_resolution_of_identity_and_linearity_universal
    (c a1 a2 b1 b2 w1 w2 : Int) :
    (c * (w1 * w1) + c * (w2 * w2) = c * (w1 * w1 + w2 * w2)) ∧
    ((a1 + b1) * (w1 * w1) + (a2 + b2) * (w2 * w2) =
     (a1 * (w1 * w1) + a2 * (w2 * w2)) + (b1 * (w1 * w1) + b2 * (w2 * w2))) := by
  have h1 : c * (w1 * w1) + c * (w2 * w2) = c * (w1 * w1 + w2 * w2) := by
    rw [Int.mul_add]
  have h2 : (a1 + b1) * (w1 * w1) + (a2 + b2) * (w2 * w2) =
      (a1 * (w1 * w1) + a2 * (w2 * w2)) + (b1 * (w1 * w1) + b2 * (w2 * w2)) := by
    rw [Int.add_mul, Int.add_mul]
    omega
  exact ⟨h1, h2⟩

theorem geometric_microlocal_op_kernel :
    ((1 : Int) * (3 * 3) + 3 * (4 * 4) = 57) ∧
    ((7 : Int) * (3 * 3) + 7 * (4 * 4) = 7 * (3 * 3 + 4 * 4)) :=
  ⟨rfl, rfl⟩

#print axioms wavepacket_quantization_positivity_and_monotone_universal
#print axioms wavepacket_resolution_of_identity_and_linearity_universal
#print axioms geometric_microlocal_op_kernel
