namespace RobustWolfeConjugateGrad

theorem cone_ordering_reflexive (y : Int) :
    0 <= y - y := by
  rw [Int.sub_self]
  exact Int.le_refl 0

theorem cone_ordering_transitive (x y z : Int)
    (h1 : 0 <= y - x) (h2 : 0 <= z - y) :
    0 <= z - x := by
  have hsum := Int.add_nonneg h1 h2
  have hid : (y - x) + (z - y) = z - x := by
    simp only [Int.sub_eq_add_neg]
    have g : y + -x + (z + -y) = z + -x + (y + -y) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_zero]
  rw [hid] at hsum
  exact hsum

theorem dual_cone_pairing_nonneg (w1 y1 w2 y2 : Int)
    (hw1 : 0 <= w1) (hy1 : 0 <= y1) (hw2 : 0 <= w2) (hy2 : 0 <= y2) :
    0 <= w1 * y1 + w2 * y2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hy1) (Int.mul_nonneg hw2 hy2)

theorem gerstewitz_subadditive (p1 p2 p12 : Int) (h : p12 <= p1 + p2) :
    0 <= p1 + p2 - p12 :=
  Int.sub_nonneg_of_le h

theorem finite_max_scenario_dominates (h1 h2 f : Int) (h : f = h1 + h2)
    (h1_pos : 0 <= h1) (h2_pos : 0 <= h2) :
    h1 <= f := by
  rw [h]
  have _h1p := h1_pos
  exact Int.le_add_of_nonneg_right h2_pos

theorem wolfe_sufficient_descent (fx fnext c1 alpha slope : Int)
    (h : fnext <= fx + c1 * alpha * slope) :
    0 <= fx + c1 * alpha * slope - fnext :=
  Int.sub_nonneg_of_le h

theorem strong_wolfe_curvature (slope_next c2 slope_curr : Int)
    (h : c2 * slope_curr <= slope_next) :
    0 <= slope_next - c2 * slope_curr :=
  Int.sub_nonneg_of_le h

theorem objective_count_pos (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem uncertainty_set_cardinality (p : Nat) (hp : 1 <= p) :
    0 < p :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hp

theorem weak_efficiency_gap (f1 f2 : Int) (h : f1 <= f2) :
    0 <= f2 - f1 :=
  Int.sub_nonneg_of_le h

theorem critical_point_psi_nonpos (psi : Int) (h : psi <= 0) :
    0 <= -psi :=
  Int.neg_nonneg_of_nonpos h

theorem conjugate_direction_beta_nonneg (num den : Int) (hn : 0 <= num) (hd : 0 < den) :
    0 <= num * den :=
  Int.mul_nonneg hn (Int.le_of_lt hd)

theorem step_length_positive (alpha : Int) (ha : 0 < alpha) :
    0 < alpha + 1 :=
  Int.add_pos ha (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem lipschitz_constant_bound (d z lip : Int) (h : d <= lip * z) :
    0 <= lip * z - d :=
  Int.sub_nonneg_of_le h

theorem zoutendijk_series_summable (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem convexity_midpoint_upper (fa fb fmid : Int) (h : 2 * fmid <= fa + fb) :
    0 <= fa + fb - 2 * fmid :=
  Int.sub_nonneg_of_le h

theorem scenario_reindexing_symm (i j : Nat) :
    i + j = j + i :=
  Nat.add_comm i j

theorem interior_cone_strict_pos (y : Int) (hy : 0 < y) :
    0 < y + 0 := by
  rw [Int.add_zero]
  exact hy

theorem iteration_telescoping (f0 f1 f2 : Int) :
    (f0 - f1) + (f1 - f2) = f0 - f2 := by
  simp only [Int.sub_eq_add_neg]
  have g : f0 + -f1 + (f1 + -f2) = f0 + -f2 + (-f1 + f1) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

theorem dimension_space_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

end RobustWolfeConjugateGrad
