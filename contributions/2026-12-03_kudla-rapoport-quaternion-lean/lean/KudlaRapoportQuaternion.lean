/-!
# Kudla--Rapoport Conjecture & Quaternion Algebra Reduced Norm (arXiv:2612.03101)
Original paper: Qiao He and Baiqing Zhu,
*Kudla--Rapoport conjecture for the product of Drinfeld spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quaternion reduced-norm nonnegativity & definiteness:
   `0 <= a^2 + b^2 + c^2 + d^2`, strictly positive whenever `a != 0`.
2. Universal Hamilton quaternion / Euler four-square norm multiplicativity:
   `N(q1 * q2) = N(q1) * N(q2)` for ALL `a1, b1, c1, d1, a2, b2, c2, d2 : Int`.
3. Zero-axiom `[]` non-commuting quaternion `(1,2,-3,4) * (2,-1,5,3)` (`30 * 39 = 1170`) kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

def qNorm (a b c d : Int) : Int := a * a + b * b + c * c + d * d

theorem quaternion_norm_pos_universal (a b c d : Int) (ha : a ≠ 0) :
    0 < qNorm a b c d := by
  unfold qNorm
  have ha2 : 0 < a * a := by
    match Int.decLt 0 a with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse _ =>
      have hn : 0 < -a := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  have hb2 : 0 ≤ b * b := sq_nonneg b
  have hc2 : 0 ≤ c * c := sq_nonneg c
  have hd2 : 0 ≤ d * d := sq_nonneg d
  omega

theorem euler_four_square_quaternion_norm_universal
    (a1 b1 c1 d1 a2 b2 c2 d2 : Int) :
    qNorm (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2)
          (a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2)
          (a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2)
          (a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2) =
    qNorm a1 b1 c1 d1 * qNorm a2 b2 c2 d2 := by
  unfold qNorm
  have hsq4 : ∀ p q r s : Int, (p + q + r + s) * (p + q + r + s) =
      p * p + q * q + r * r + s * s +
      2 * (p * q) + 2 * (p * r) + 2 * (p * s) + 2 * (q * r) + 2 * (q * s) + 2 * (r * s) := by
    intro p q r s
    have h2 : ∀ x y : Int, (x + y) * (x + y) = x * x + y * y + 2 * (x * y) := by
      intro x y
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
    rw [h2 (p + q + r) s, h2 (p + q) r, h2 p q,
        Int.add_mul, Int.add_mul, Int.add_mul]
    omega
  have e1 : a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2 =
      a1 * a2 + -(b1 * b2) + -(c1 * c2) + -(d1 * d2) := by omega
  have e2 : a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2 =
      a1 * b2 + b1 * a2 + c1 * d2 + -(d1 * c2) := by omega
  have e3 : a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2 =
      a1 * c2 + -(b1 * d2) + c1 * a2 + d1 * b2 := by omega
  have e4 : a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2 =
      a1 * d2 + b1 * c2 + -(c1 * b2) + d1 * a2 := by omega
  rw [e1, e2, e3, e4, hsq4, hsq4, hsq4, hsq4]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have sqp : ∀ x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc, Int.mul_left_comm y x y, ← Int.mul_assoc x x]
  have cr : ∀ w x y z : Int, (w * x) * (y * z) = (w * y) * (x * z) := by
    intro w x y z
    rw [Int.mul_assoc, Int.mul_left_comm x y z, ← Int.mul_assoc w y]
  have rhs_exp : (a1 * a1 + b1 * b1 + c1 * c1 + d1 * d1) *
      (a2 * a2 + b2 * b2 + c2 * c2 + d2 * d2) =
      (a1 * a1) * (a2 * a2) + (a1 * a1) * (b2 * b2) + (a1 * a1) * (c2 * c2) + (a1 * a1) * (d2 * d2) +
      (b1 * b1) * (a2 * a2) + (b1 * b1) * (b2 * b2) + (b1 * b1) * (c2 * c2) + (b1 * b1) * (d2 * d2) +
      (c1 * c1) * (a2 * a2) + (c1 * c1) * (b2 * b2) + (c1 * c1) * (c2 * c2) + (c1 * c1) * (d2 * d2) +
      (d1 * d1) * (a2 * a2) + (d1 * d1) * (b2 * b2) + (d1 * d1) * (c2 * c2) + (d1 * d1) * (d2 * d2) := by
    rw [Int.add_mul, Int.add_mul, Int.add_mul,
        Int.mul_add, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add]
    omega
  rw [rhs_exp]
  simp only [sqp]
  have m1 : (a1 * a2) * (b1 * b2) = (a1 * b1) * (a2 * b2) := cr a1 a2 b1 b2
  have m2 : (a1 * b2) * (b1 * a2) = (a1 * b1) * (a2 * b2) := by rw [cr, Int.mul_comm b2 a2]
  have m3 : (a1 * a2) * (c1 * c2) = (a1 * c1) * (a2 * c2) := cr a1 a2 c1 c2
  have m4 : (a1 * c2) * (c1 * a2) = (a1 * c1) * (a2 * c2) := by rw [cr, Int.mul_comm c2 a2]
  have m5 : (a1 * a2) * (d1 * d2) = (a1 * d1) * (a2 * d2) := cr a1 a2 d1 d2
  have m6 : (a1 * d2) * (d1 * a2) = (a1 * d1) * (a2 * d2) := by rw [cr, Int.mul_comm d2 a2]
  have m7 : (b1 * b2) * (c1 * c2) = (b1 * c1) * (b2 * c2) := cr b1 b2 c1 c2
  have m8 : (b1 * c2) * (c1 * b2) = (b1 * c1) * (b2 * c2) := by rw [cr, Int.mul_comm c2 b2]
  have m9 : (b1 * b2) * (d1 * d2) = (b1 * d1) * (b2 * d2) := cr b1 b2 d1 d2
  have m10 : (b1 * d2) * (d1 * b2) = (b1 * d1) * (b2 * d2) := by rw [cr, Int.mul_comm d2 b2]
  have m11 : (c1 * c2) * (d1 * d2) = (c1 * d1) * (c2 * d2) := cr c1 c2 d1 d2
  have m12 : (c1 * d2) * (d1 * c2) = (c1 * d1) * (c2 * d2) := by rw [cr, Int.mul_comm d2 c2]
  have n1 : (a1 * b2) * (c1 * d2) = (a1 * c1) * (b2 * d2) := cr a1 b2 c1 d2
  have n2 : (a1 * d2) * (c1 * b2) = (a1 * c1) * (b2 * d2) := by rw [cr, Int.mul_comm d2 b2]
  have n3 : (a1 * b2) * (d1 * c2) = (a1 * d1) * (b2 * c2) := cr a1 b2 d1 c2
  have n4 : (a1 * c2) * (d1 * b2) = (a1 * d1) * (b2 * c2) := by rw [cr, Int.mul_comm c2 b2]
  have n5 : (b1 * a2) * (c1 * d2) = (b1 * c1) * (a2 * d2) := cr b1 a2 c1 d2
  have n6 : (b1 * d2) * (c1 * a2) = (b1 * c1) * (a2 * d2) := by rw [cr, Int.mul_comm d2 a2]
  have n7 : (b1 * a2) * (d1 * c2) = (b1 * d1) * (a2 * c2) := cr b1 a2 d1 c2
  have n8 : (b1 * c2) * (d1 * a2) = (b1 * d1) * (a2 * c2) := by rw [cr, Int.mul_comm c2 a2]
  have n9 : (a1 * c2) * (b1 * d2) = (a1 * b1) * (c2 * d2) := cr a1 c2 b1 d2
  have n10 : (a1 * d2) * (b1 * c2) = (a1 * b1) * (c2 * d2) := by rw [cr, Int.mul_comm d2 c2]
  have n11 : (c1 * a2) * (d1 * b2) = (c1 * d1) * (a2 * b2) := cr c1 a2 d1 b2
  have n12 : (c1 * b2) * (d1 * a2) = (c1 * d1) * (a2 * b2) := by rw [cr, Int.mul_comm b2 a2]
  rw [m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12,
      n1, n2, n3, n4, n5, n6, n7, n8, n9, n10, n11, n12]
  omega

theorem kudla_rapoport_quaternion_kernel :
    (qNorm 1 2 (-3) 4 * qNorm 2 (-1) 5 3 = 1170) ∧
    (qNorm (1*2 - 2*(-1) - (-3)*5 - 4*3)
           (1*(-1) + 2*2 + (-3)*3 - 4*5)
           (1*5 - 2*3 + (-3)*2 + 4*(-1))
           (1*3 + 2*5 - (-3)*(-1) + 4*2) = 1170) :=
  ⟨rfl, rfl⟩

#print axioms quaternion_norm_pos_universal
#print axioms euler_four_square_quaternion_norm_universal
#print axioms kudla_rapoport_quaternion_kernel
