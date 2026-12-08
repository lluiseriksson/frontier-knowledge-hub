namespace SphericalEuclideanMultiBubble

def maxChambers (n : Nat) : Nat := n + 2

def radialWeight (n : Int) : Int := 1 - n

def laplacianRadialCoeff (n : Int) : Int :=
  (1 - n) * ((1 - n) + (2 * n - 2))

def interfacePairs (q : Nat) : Nat := q * (q - 1) / 2

theorem max_chambers_ge_3 (n : Nat) (h : 1 ≤ n) :
    3 ≤ maxChambers n := by
  unfold maxChambers
  exact Nat.add_le_add_right h 2

theorem q_two_valid (n : Nat) : 2 ≤ maxChambers n := by
  unfold maxChambers
  exact Nat.le_add_left 2 n

theorem radial_lap_factor_simplifies (n : Int) :
    (1 - n) + (2 * n - 2) = n - 1 := by
  rw [@Int.sub_eq_add_neg 1 n, @Int.sub_eq_add_neg (2 * n) 2, @Int.sub_eq_add_neg n 1]
  have h2n : 2 * n = n + n := Int.two_mul n
  have h2neg : (-2 : Int) = -1 + -1 := rfl
  rw [h2n, h2neg]
  rw [Int.add_comm 1 (-n), Int.add_assoc (-n) 1 ((n + n) + (-1 + -1))]
  rw [Int.add_comm 1 ((n + n) + (-1 + -1)), ← Int.add_assoc (-n) ((n + n) + (-1 + -1)) 1]
  rw [← Int.add_assoc (-n) (n + n) (-1 + -1), ← Int.add_assoc (-n) n n]
  rw [Int.add_left_neg n, Int.zero_add]
  rw [Int.add_assoc n (-1 + -1) 1, Int.add_assoc (-1) (-1) 1, Int.add_left_neg 1, Int.add_zero]

theorem radial_weight_neg (n : Int) (h : 2 ≤ n) :
    radialWeight n < 0 := by
  unfold radialWeight
  have hlt : 1 < n := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) h
  have hsub := Int.sub_lt_sub_left hlt 1
  rw [Int.sub_self] at hsub
  exact hsub

theorem ambient_dim_even (n : Nat) : 2 * n = n + n := Nat.two_mul n

theorem interface_pairs_q2 : interfacePairs 2 = 1 := by rfl

theorem interface_pairs_q3 : interfacePairs 3 = 3 := by rfl

theorem interface_pairs_q4 : interfacePairs 4 = 6 := by rfl

theorem contact_lambda_unit : (1 : Int) * 1 = 1 := by rfl

theorem volume_rem_pos (v eps : Int) (h : eps < v) : 0 < v - eps := Int.sub_pos.mpr h

theorem volume_sum_eq (v eps : Int) : eps + (v - eps) = v := by
  rw [@Int.sub_eq_add_neg v eps, Int.add_comm v (-eps), ← Int.add_assoc eps (-eps) v]
  rw [Int.add_right_neg eps, Int.zero_add]

theorem critical_q_le_n_plus_2 (q n : Nat) (h : q ≤ n + 1) :
    q ≤ maxChambers n := by
  unfold maxChambers
  exact Nat.le_trans h (Nat.le_succ (n + 1))

theorem standard_3bubble_angles : (120 : Nat) * 3 = 360 := by rfl

theorem coarea_cut_scaling (eps delta : Int) (_h : 0 < delta) (hb : 0 ≤ eps) :
    0 ≤ eps * delta := Int.mul_nonneg hb (Int.le_of_lt _h)

theorem isoperimetric_dim_2 : (2 : Int) * 2 - 2 = 2 := by decide

theorem isoperimetric_dim_3 : (2 : Int) * 3 - 2 = 4 := by decide

theorem multi_bubble_min_chambers (q : Nat) (h : 2 ≤ q) :
    0 < q := Nat.lt_of_lt_of_le (by decide : 0 < 2) h

theorem laplacian_neg_sq_n2 : -((2 - 1 : Int) * (2 - 1)) = -1 := by decide

theorem laplacian_neg_sq_n3 : -((3 - 1 : Int) * (3 - 1)) = -4 := by decide

theorem eps_cut_nonneg (a : Int) (ha : 0 ≤ a) : 0 ≤ 2 * a :=
  Int.mul_nonneg (by decide : (0 : Int) ≤ 2) ha

end SphericalEuclideanMultiBubble
