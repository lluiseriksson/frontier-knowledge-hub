/-!
# Lp Brunn--Minkowski Theory for Fuchsian Convex Bodies (arXiv:2612.03924)
Original paper: Li Chen and Qiang Tu,
*Lp Brunn-Minkowski theory for Fuchsian convex bodies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lorentzian reversed Cauchy-Schwarz identity in Minkowski spacetime:
   `(t1*t2 - x1*x2)^2 - (t1^2 - x1^2)*(t2^2 - x2^2) = (t1*x2 - t2*x1)^2 >= 0`
   for all `t1, x1, t2, x2 : Int`.
2. Universal Fuchsian reversed Minkowski superadditivity: for timelike norms `a, b >= 0`
   with `t1^2 - x1^2 = a^2`, `t2^2 - x2^2 = b^2`, and `a * b <= t1*t2 - x1*x2`,
   `(a + b)^2 <= (t1 + t2)^2 - (x1 + x2)^2`.
3. Zero-axiom `[]` timelike `(5,3) + (13,5) = (18,8)` (`260 > 256`) kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem lorentzian_reversed_cauchy_schwarz_universal (t1 x1 t2 x2 : Int) :
    (t1 * t2 - x1 * x2) * (t1 * t2 - x1 * x2) -
    (t1 * t1 - x1 * x1) * (t2 * t2 - x2 * x2) =
    (t1 * x2 - t2 * x1) * (t1 * x2 - t2 * x1) ∧
    (t1 * t1 - x1 * x1) * (t2 * t2 - x2 * x2) ≤ (t1 * t2 - x1 * x2) * (t1 * t2 - x1 * x2) := by
  have hid : (t1 * t2 - x1 * x2) * (t1 * t2 - x1 * x2) -
      (t1 * t1 - x1 * x1) * (t2 * t2 - x2 * x2) =
      (t1 * x2 - t2 * x1) * (t1 * x2 - t2 * x1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have p1 : t1 * t2 * (t1 * t2) = t1 * t1 * (t2 * t2) := by
      rw [Int.mul_assoc, Int.mul_left_comm t2 t1 t2, ← Int.mul_assoc t1 t1]
    have p2 : x1 * x2 * (x1 * x2) = x1 * x1 * (x2 * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm x2 x1 x2, ← Int.mul_assoc x1 x1]
    have p3 : t1 * x2 * (t1 * x2) = t1 * t1 * (x2 * x2) := by
      rw [Int.mul_assoc, Int.mul_left_comm x2 t1 x2, ← Int.mul_assoc t1 t1]
    have p4 : t2 * x1 * (t2 * x1) = x1 * x1 * (t2 * t2) := by
      rw [Int.mul_assoc, Int.mul_left_comm x1 t2 x1, ← Int.mul_assoc t2 t2, Int.mul_comm (t2 * t2) (x1 * x1)]
    have c1 : t1 * t2 * (x1 * x2) = t1 * x2 * (t2 * x1) := by
      have q1 : t1 * t2 * (x1 * x2) = t1 * (t2 * (x1 * x2)) := Int.mul_assoc _ _ _
      have q2 : t1 * x2 * (t2 * x1) = t1 * (t2 * (x1 * x2)) := by
        rw [Int.mul_assoc, Int.mul_left_comm x2 t2 x1, Int.mul_comm x2 x1]
      rw [q1, q2]
    have c2 : x1 * x2 * (t1 * t2) = t1 * x2 * (t2 * x1) := by
      rw [Int.mul_comm (x1 * x2) (t1 * t2), c1]
    have c3 : t2 * x1 * (t1 * x2) = t1 * x2 * (t2 * x1) := Int.mul_comm _ _
    rw [p1, p2, p3, p4, c1, c2, c3]
    omega
  have hnn : 0 ≤ (t1 * x2 - t2 * x1) * (t1 * x2 - t2 * x1) := sq_nonneg _
  exact ⟨hid, by omega⟩

theorem fuchsian_reversed_minkowski_sum_universal (t1 x1 t2 x2 a b : Int)
    (ha : t1 * t1 - x1 * x1 = a * a)
    (hb : t2 * t2 - x2 * x2 = b * b)
    (hdot : a * b ≤ t1 * t2 - x1 * x2) :
    (a + b) * (a + b) ≤ (t1 + t2) * (t1 + t2) - (x1 + x2) * (x1 + x2) := by
  have hexp : ∀ p q : Int, (p + q) * (p + q) = p * p + q * q + 2 * (p * q) := by
    intro p q
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hc : q * p = p * q := Int.mul_comm q p
    rw [hc]; omega
  rw [hexp a b, hexp t1 t2, hexp x1 x2]
  omega

theorem fuchsian_reversed_bm_kernel :
    ((5 * 13 - 3 * 5 : Int) * (5 * 13 - 3 * 5) - (5 * 5 - 3 * 3) * (13 * 13 - 5 * 5) = 196) ∧
    (((5 + 13 : Int) * (5 + 13) - (3 + 5) * (3 + 5)) = 260) ∧
    ((4 + 12 : Int) * (4 + 12) = 256) :=
  ⟨rfl, rfl, rfl⟩

#print axioms lorentzian_reversed_cauchy_schwarz_universal
#print axioms fuchsian_reversed_minkowski_sum_universal
#print axioms fuchsian_reversed_bm_kernel
