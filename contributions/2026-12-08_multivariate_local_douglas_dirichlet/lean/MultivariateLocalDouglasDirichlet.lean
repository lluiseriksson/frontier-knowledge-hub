namespace MultivariateLocalDouglasDirichlet

def normSq2 (x y : Int) : Int := x * x + y * y

def normSq3 (x y z : Int) : Int := x * x + y * y + z * z

def dot3 (x1 y1 z1 x2 y2 z2 : Int) : Int :=
  x1 * x2 + y1 * y2 + z1 * z2

def poissonNum (nz den : Int) : Int := den - nz

def boundarySeq (c0 b n : Int) : Int := c0 + b * n

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem pythagorean_sphere_3_4_5 : normSq2 3 4 = 5 * 5 := by rfl

theorem pythagorean_sphere_5_12_13 : normSq2 5 12 = 13 * 13 := by rfl

theorem pythagorean_sphere_8_15_17 : normSq2 (-8) 15 = 17 * 17 := by rfl

theorem pythagorean_sphere_2_2_1_3 : normSq3 2 2 1 = 3 * 3 := by rfl

theorem pythagorean_sphere_2_3_6_7 : normSq3 2 3 6 = 7 * 7 := by rfl

theorem pythagorean_sphere_1_4_8_9 : normSq3 1 4 8 = 9 * 9 := by rfl

theorem normSq2_nonneg (x y : Int) : 0 ≤ normSq2 x y := by
  unfold normSq2
  exact Int.add_nonneg (int_sq_nonneg x) (int_sq_nonneg y)

theorem normSq3_nonneg (x y z : Int) : 0 ≤ normSq3 x y z := by
  unfold normSq3
  exact Int.add_nonneg
    (Int.add_nonneg (int_sq_nonneg x) (int_sq_nonneg y))
    (int_sq_nonneg z)

theorem poisson_num_pos_inside_ball (nz den : Int) (h : nz < den) :
    0 < poissonNum nz den := by
  unfold poissonNum
  exact Int.sub_pos.mpr h

theorem poisson_radial_diff_factor (s t : Int) :
    s * s - t * t = (s - t) * (s + t) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm t s]
  rw [@Int.sub_eq_add_neg (s * s + s * t) (s * t + t * t), Int.neg_add]
  rw [Int.add_assoc (s * s) (s * t) (-(s * t) + -(t * t))]
  rw [← Int.add_assoc (s * t) (-(s * t)) (-(t * t)), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg (s * s) (t * t)).symm

theorem boundary_seq_first_diff (c0 b n : Int) :
    boundarySeq c0 b (n + 1) - boundarySeq c0 b n = b := by
  unfold boundarySeq
  rw [Int.mul_add, Int.mul_one, ← Int.add_assoc]
  rw [Int.add_comm (c0 + b * n) b, Int.add_sub_cancel]

theorem boundary_seq_second_diff_zero (c0 b n : Int) :
    (boundarySeq c0 b (n + 2) - boundarySeq c0 b (n + 1)) -
      (boundarySeq c0 b (n + 1) - boundarySeq c0 b n) = 0 := by
  have h1 : boundarySeq c0 b (n + 1) - boundarySeq c0 b n = b :=
    boundary_seq_first_diff c0 b n
  have h2 : boundarySeq c0 b (n + 2) - boundarySeq c0 b (n + 1) = b := by
    have hn : n + 2 = (n + 1) + 1 := (Int.add_assoc n 1 1).symm
    rw [hn]
    exact boundary_seq_first_diff c0 b (n + 1)
  rw [h2, h1, Int.sub_self]

theorem boundary_seq_first_diff_nonneg (c0 b n : Int) (hb : 0 ≤ b) :
    0 ≤ boundarySeq c0 b (n + 1) - boundarySeq c0 b n := by
  rw [boundary_seq_first_diff]
  exact hb

theorem green_phi_symmetric (z1 w1 : Int) :
    (1 - z1) * (1 - w1) = (1 - w1) * (1 - z1) := by
  exact Int.mul_comm (1 - z1) (1 - w1)

theorem dist_sq_symmetric (x1 y1 x2 y2 : Int) :
    normSq2 (x1 - x2) (y1 - y2) = normSq2 (x2 - x1) (y2 - y1) := by
  unfold normSq2
  have hx : (x1 - x2) * (x1 - x2) = (x2 - x1) * (x2 - x1) := by
    have hneg : x1 - x2 = -(x2 - x1) := by
      rw [@Int.sub_eq_add_neg x2 x1, Int.neg_add, Int.neg_neg, Int.add_comm (-x2) x1]
      exact (@Int.sub_eq_add_neg x1 x2).symm
    rw [hneg, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have hy : (y1 - y2) * (y1 - y2) = (y2 - y1) * (y2 - y1) := by
    have hneg : y1 - y2 = -(y2 - y1) := by
      rw [@Int.sub_eq_add_neg y2 y1, Int.neg_add, Int.neg_neg, Int.add_comm (-y2) y1]
      exact (@Int.sub_eq_add_neg y1 y2).symm
    rw [hneg, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hx, hy]

theorem dot3_symm (x1 y1 z1 x2 y2 z2 : Int) :
    dot3 x1 y1 z1 x2 y2 z2 = dot3 x2 y2 z2 x1 y1 z1 := by
  unfold dot3
  rw [Int.mul_comm x1 x2, Int.mul_comm y1 y2, Int.mul_comm z1 z2]

theorem two_factor_normal_limit_at_one : 1 + 1 = 2 := by rfl

theorem hyperexpansive_alt_signs_concrete : 1 ≥ 0 ∧ -2 ≤ 0 ∧ 4 ≥ 0 := by
  exact ⟨by decide, by decide, by decide⟩

theorem douglas_difference_sq_nonneg (a b : Int) : 0 ≤ (a - b) * (a - b) := by
  exact int_sq_nonneg (a - b)

theorem radial_limit_monotone_dyadic (k : Nat) : 2 ^ k ≤ 2 ^ (k + 1) := by
  rw [Nat.pow_succ]
  exact Nat.le_mul_of_pos_right (2 ^ k) (by decide : 0 < 2)

end MultivariateLocalDouglasDirichlet
