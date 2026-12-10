namespace SystemStrengthEquivMachines

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem fault_level_sensitivity_nonneg (sb zmi zmm : Int) (hs : 0 <= sb) :
    0 <= sb * ((zmi * zmm) * (zmi * zmm)) :=
  Int.mul_nonneg hs (sq_nonneg (zmi * zmm))

theorem system_strength_requirement (fm rk : Int) (h : rk <= fm) :
    0 <= fm - rk :=
  Int.sub_nonneg_of_le h

theorem equivalent_admittance_monotone (y0 s : Int) (hs : 0 <= s) :
    y0 <= y0 + s :=
  Int.le_add_of_nonneg_right hs

theorem hadamard_square_entry_nonneg (z : Int) :
    0 <= z * z :=
  sq_nonneg z

theorem jacobian_diagonal_dominant_det :
    (1 : Int) * 400 - 1 * 1 = 399 := rfl

theorem bus_matrix_det_positive (b1 b2 c : Int) (h : c * c < b1 * b2) :
    0 < b1 * b2 - c * c :=
  Int.sub_pos_of_lt h

theorem base_power_sb_positive (sb : Int) (h : 0 < sb) :
    0 < sb * 1 := by
  rw [Int.mul_one]
  exact h

theorem minimal_total_strength_nonneg (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem conservation_worst_case_le (f1 f2 : Int) (h : f1 <= f2) :
    0 <= f2 - f1 :=
  Int.sub_nonneg_of_le h

theorem node_count_positive (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem diagonal_admittance_shift (b y s : Int) :
    (b + y) + s = b + (y + s) :=
  Int.add_assoc b y s

theorem symmetric_susceptance_entry (b12 b21 : Int) (h : b12 = b21) :
    b12 - b21 = 0 := by
  rw [h, Int.sub_self]

theorem equality_rule_slack_zero (fk rk : Int) (h : fk = rk) :
    fk - rk = 0 := by
  rw [h, Int.sub_self]

theorem trace_additivity (d1 d2 : Int) :
    d1 + d2 = d2 + d1 :=
  Int.add_comm d1 d2

theorem inverse_scaling_pos (z : Int) (hz : 0 < z) :
    0 < z * z :=
  Int.mul_pos hz hz

theorem margin_slack_nonneg (f_em r_req : Int) (h : r_req <= f_em) :
    0 <= f_em - r_req :=
  Int.sub_nonneg_of_le h

theorem grid_node_partition (k n : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem fault_current_pos (v z : Int) (hv : 0 < v) (hz : 0 < z) :
    0 < v * z :=
  Int.mul_pos hv hz

theorem uncertainty_corner_bound (u m : Int) (h : u <= m) :
    0 <= m - u :=
  Int.sub_nonneg_of_le h

theorem zero_injection_delta : (0 : Int) * 0 = 0 := rfl

end SystemStrengthEquivMachines
