namespace ErdoesSparseHalvesOneThird

theorem completion_cost_parallelogram (h1 h2 : Int) :
    2 * (h1 * h1 + h2 * h2) = (h1 + h2) * (h1 + h2) + (h1 - h2) * (h1 - h2) := by
  rw [Int.add_mul, Int.sub_mul]
  repeat rw [Int.mul_add]
  repeat rw [Int.mul_sub]
  have hc : h2 * h1 = h1 * h2 := Int.mul_comm h2 h1
  rw [hc]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  have z : h1 * h2 + -(h1 * h2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((h1 * h1 + h1 * h2) + (h1 * h2 + h2 * h2)) +
      ((h1 * h1 + -(h1 * h2)) + (-(h1 * h2) + h2 * h2)) =
      ((h1 * h1 + h1 * h1) + (h2 * h2 + h2 * h2)) +
        ((h1 * h2 + -(h1 * h2)) + (h1 * h2 + -(h1 * h2))) := by ac_rfl
  rw [har, z, Int.add_zero, Int.add_zero, ← Int.two_mul (h1 * h1), ← Int.two_mul (h2 * h2),
    ← Int.mul_add]

theorem c5_blowup_min_degree_gt_third (m : Nat) (hm : 0 < m) :
    10 * m < 3 * (4 * m) := by
  have h12 : 3 * (4 * m) = 12 * m := by rw [← Nat.mul_assoc]
  rw [h12]
  exact Nat.mul_lt_mul_of_pos_right (Nat.le_add_right 11 1) hm

theorem c5_blowup_half_edges_exact (m : Nat) :
    50 * (2 * m * m) = (10 * m) * (10 * m) := by
  have ha : 50 * (2 * m * m) = (50 * 2) * (m * m) := by ac_rfl
  have hb : (10 * m) * (10 * m) = (10 * 10) * (m * m) := by ac_rfl
  have he : (50 : Nat) * 2 = 10 * 10 := rfl
  rw [ha, hb, he]

theorem structural_thresholds_ordered :
    (1 : Nat) * 10 < 15 * 1 ∧ (1 : Nat) * 48 < 5 * 10 :=
  And.intro (Nat.le_add_right 11 4) (Nat.le_add_right 49 1)

theorem pair_orders_sum_c (n vt sxj syj sk : Int) :
    (n - vt - syj - sxj) + (n - vt - sk) = 2 * n - 2 * vt - sxj - syj - sk := by
  rw [Int.two_mul n, Int.two_mul vt]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  ac_rfl

theorem triangle_free_mantel_vs_sparse_half : (2 : Nat) < 50 := Nat.le_add_right 3 47

theorem vega_automorphism_order_two (k : Nat) : k + k = 2 * k := (Nat.two_mul k).symm

theorem nonneg_difference_squared (a b : Int) : 0 <= (a - b) * (a - b) :=
  match Int.le_total 0 (a - b) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (a - b) (a - b)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem half_size_floor_upper (n : Nat) : 2 * (n / 2) <= n := by
  have h := Nat.div_add_mod n 2
  have hle : 2 * (n / 2) <= 2 * (n / 2) + n % 2 := Nat.le_add_right _ _
  rw [h] at hle
  exact hle

theorem color_class_count_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem border_size_positive (v : Nat) (hv : 0 < v) : 0 < v := hv

theorem degree_above_third_strict (d n : Nat) (h : n < 3 * d) :
    0 < 3 * d - n := Nat.sub_pos_of_lt h

theorem erdos_conjecture_bound_50_pos : (50 : Nat) > 0 := Nat.succ_pos 49

theorem matching_extension_adds_edges (e0 de : Int) (hd : 0 <= de) :
    e0 <= e0 + de := Int.le_add_of_nonneg_right hd

theorem vega_blowup_index_ge_three (i : Nat) (hi : 3 <= i) : 1 <= i :=
  Nat.le_trans (Nat.le_add_right 1 2) hi

theorem edge_count_nonneg (e : Nat) : 0 <= e := Nat.zero_le e

theorem subset_partition_sum (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem independent_part_zero_edges (a : Nat) : a * 0 = 0 := Nat.mul_zero a

theorem cycle_degree_symmetry (u v : Int) : u + v = v + u := Int.add_comm u v

theorem sparse_half_monotone_in_n (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 := Int.sub_nonneg.mpr h

end ErdoesSparseHalvesOneThird
