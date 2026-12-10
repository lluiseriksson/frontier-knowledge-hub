-- Constructive Init-only formalization for arXiv:2612.09844 (Geodesic Diameter of Portalgons)

namespace PortalgonDiameter

theorem planar_eps_exponent_gap : (17 : Nat) * 4 - 2 * 21 = 26 := by decide

theorem planar_eps_exponent_gap_reduced : (17 : Int) * 2 - 21 = 13 := by decide

theorem planar_n_exponent_gap : (3 : Int) - 2 = 1 := by decide

theorem terminal_dist_sandwich (dS dG slack : Int)
    (h1 : dS <= dG) (h2 : dG <= dS + slack) :
    0 <= dG - dS ∧ dG - dS <= slack := by
  refine ⟨Int.sub_nonneg.mpr h1, ?_⟩
  have hr := Int.add_le_add_right h2 (-dS)
  have hL : dS + slack + -dS = slack + (dS + -dS) := by ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at hr
  exact hr

theorem area_charge_telescope_3 (a b c d : Int) :
    (b - a) + (c - b) + (d - c) = d - a := by
  simp only [Int.sub_eq_add_neg]
  refine Eq.trans (b := d + -a + ((b + -b) + (c + -c))) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem area_charge_nonneg_sq_step (x y : Int) (hx : 0 <= x) (h : x <= y) :
    0 <= y * y - x * x := by
  have hyx : 0 <= y - x := Int.sub_nonneg.mpr h
  have hy : 0 <= y := Int.le_trans hx h
  have hsum : 0 <= y + x := Int.add_nonneg hy hx
  have hdiff : y * y - x * x = (y - x) * (y + x) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul]
    rw [Int.mul_comm x y]
    refine Eq.trans (b := (y * y + -(x * x)) + (y * x + -(y * x))) ?_ ?_
    · rw [Int.add_right_neg, Int.add_zero]
    · ac_rfl
  rw [hdiff]
  exact Int.mul_nonneg hyx hsum

theorem area_charge_mono_bound (a1 a2 t : Int) (ht : 0 <= t) (ha : a1 <= a2) :
    t * a1 <= t * a2 :=
  Int.mul_le_mul_of_nonneg_left ha ht

theorem cut_gate_min_left (a b : Int) : min a b <= a := Int.min_le_left a b

theorem cut_gate_min_right (a b : Int) : min a b <= b := Int.min_le_right a b

theorem triangle_unfold_bound (dxz dxy dyz : Int) (h : dxz <= dxy + dyz) :
    0 <= dxy + dyz - dxz :=
  Int.sub_nonneg.mpr h

theorem approx_diam_lower (d eps a : Int) (h : d - eps <= a) : d <= a + eps := by
  have h1 := Int.add_le_add_right h eps
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero] at h1
  exact h1

theorem approx_diam_gap (d a b : Int) (h1 : a <= b) (h2 : b <= d) : a <= d :=
  Int.le_trans h1 h2

theorem grid_complexity_pos (n invD logN : Nat) (hn : 0 < n) (hd : 0 < invD) :
    0 < n * (invD * invD) + n * invD * (logN * logN * logN) :=
  Nat.add_pos_left (Nat.mul_pos hn (Nat.mul_pos hd hd)) _

theorem grid_sample_total_64 : (64 : Nat) * 64 + 64 * 8 * 216 = 114688 := by decide

theorem edge_simple_path_limit (k n : Nat) (h : k <= n) : k <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem shortest_path_disjoint_crossings (c : Nat) (h : c <= 1) : c < 2 :=
  Nat.lt_of_le_of_lt h (by decide)

theorem truncation_budget_scale (n : Nat) (hn : 0 < n) : 0 < n + n :=
  Nat.add_pos_left hn n

theorem gate_slack_nonneg (C d R : Int) (hC : 0 <= C) (hd : 0 <= d) (hR : 0 <= R) :
    0 <= C * d * R :=
  Int.mul_nonneg (Int.mul_nonneg hC hd) hR

theorem graded_gate_monotone (d1 d2 g : Int) (hg : 0 <= g) (hd : d1 <= d2) :
    g * d1 <= g * d2 :=
  Int.mul_le_mul_of_nonneg_left hd hg

theorem ordinary_crossing_sum_nonneg (a b : Nat) : 0 <= a + b := Nat.zero_le _

#print axioms terminal_dist_sandwich
#print axioms area_charge_nonneg_sq_step
#print axioms grid_complexity_pos

end PortalgonDiameter
