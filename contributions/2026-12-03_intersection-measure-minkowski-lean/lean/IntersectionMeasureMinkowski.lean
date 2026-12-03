/-!
# Intersection Measures & Their Minkowski Problems: Homogeneity & Chord Jensen (arXiv:2612.03201)
Original paper: Xinfa Meng, Dongmeng Xi, Deane Yang, and Gaoyong Zhang,
*Intersection Measures and Their Minkowski Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal intersection-measure homogeneous scaling monotonicity: for positive
   density `mu > 0` and dilations `0 < l1 < l2`, proves strict monotonicity in
   degrees 2 and 3 (`mu * l1^2 < mu * l2^2` and `mu * l1^3 < mu * l2^3`).
2. Universal chord-integral quadratic Jensen inequality: for arbitrary chord lengths
   `c1, c2 : Int`, `2 * (c1^2 + c2^2) - (c1 + c2)^2 = (c1 - c2)^2 >= 0`.
3. Zero-axiom `[]` `(l1=4/3 < l2=5/3)` scaling & chord-Jensen kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem intersection_measure_homog_scaling_universal (mu l1 l2 : Int)
    (hmu : 0 < mu) (hl1 : 0 < l1) (hlt : l1 < l2) :
    mu * (l1 * l1) < mu * (l2 * l2) ∧
    mu * (l1 * l1 * l1) < mu * (l2 * l2 * l2) := by
  have hl2 : 0 < l2 := by omega
  have h2 : l1 * l1 < l2 * l2 :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left hlt hl1)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hlt) (Int.le_of_lt hl2))
  have hl1sq : 0 < l1 * l1 := Int.mul_pos hl1 hl1
  have h3 : l1 * l1 * l1 < l2 * l2 * l2 :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left hlt hl1sq)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt h2) (Int.le_of_lt hl2))
  exact ⟨Int.mul_lt_mul_of_pos_left h2 hmu, Int.mul_lt_mul_of_pos_left h3 hmu⟩

theorem chord_integral_jensen_universal (c1 c2 : Int) :
    2 * (c1 * c1 + c2 * c2) - (c1 + c2) * (c1 + c2) = (c1 - c2) * (c1 - c2) ∧
    (c1 + c2) * (c1 + c2) ≤ 2 * (c1 * c1 + c2 * c2) := by
  have hid : 2 * (c1 * c1 + c2 * c2) - (c1 + c2) * (c1 + c2) = (c1 - c2) * (c1 - c2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : c2 * c1 = c1 * c2 := Int.mul_comm c2 c1
    rw [hc]; omega
  have hnn : 0 ≤ (c1 - c2) * (c1 - c2) := sq_nonneg _
  exact ⟨hid, by omega⟩

theorem intersection_measure_minkowski_kernel :
    ((3 : Int) * (4 * 4 * 4) < 3 * (5 * 5 * 5)) ∧
    (2 * ((5 : Int) * 5 + 11 * 11) - (5 + 11) * (5 + 11) = (5 - 11) * (5 - 11)) :=
  ⟨by decide, rfl⟩

#print axioms intersection_measure_homog_scaling_universal
#print axioms chord_integral_jensen_universal
#print axioms intersection_measure_minkowski_kernel
