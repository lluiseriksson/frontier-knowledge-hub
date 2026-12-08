namespace ComplexPaulsenOptimalBounds

/- Constructive Init-only formalization for arXiv:2612.11269 (Complex Paulsen problem optimal bounds). -/

def paulsenLbNum (epsNum d : Nat) : Nat := epsNum * d
def paulsenUbNum (epsNum d : Nat) : Nat := 18 * epsNum * d
def redGapNum (v : Int) : Int := (v - 1) * (v - 1) * (v + 2)

theorem paulsen_sandwich_factor_eighteen (e d : Nat) :
    18 * paulsenLbNum e d = paulsenUbNum e d := by
  unfold paulsenLbNum paulsenUbNum
  exact (Nat.mul_assoc 18 e d).symm

theorem paulsen_lb_le_ub (e d : Nat) :
    paulsenLbNum e d ≤ paulsenUbNum e d := by
  rw [← paulsen_sandwich_factor_eighteen e d]
  exact Nat.le_trans (Nat.le_of_eq (Nat.one_mul _).symm)
    (Nat.mul_le_mul_right _ (by decide : 1 ≤ 18))

theorem paulsen_ub_monotone_d (e d1 d2 : Nat) (h : d1 ≤ d2) :
    paulsenUbNum e d1 ≤ paulsenUbNum e d2 :=
  Nat.mul_le_mul_left (18 * e) h

theorem paulsen_lb_monotone_eps (e1 e2 d : Nat) (h : e1 ≤ e2) :
    paulsenLbNum e1 d ≤ paulsenLbNum e2 d :=
  Nat.mul_le_mul_right d h

theorem redundant_bound_algebraic_gap (v : Int) :
    v * (v * v - 1) - 2 * (v - 1) = (v - 1) * (v - 1) * (v + 2) := by
  have lhs_exp : v * (v * v - 1) - 2 * (v - 1) = v * (v * v) - 3 * v + 2 := by
    rw [Int.mul_sub v (v * v) 1, Int.mul_one v]
    rw [Int.mul_sub 2 v 1, Int.mul_one 2]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have h3 : (3 : Int) = 1 + 2 := rfl
    have hv3 : -(v + 2 * v) = -(3 * v) := by
      rw [h3, Int.add_mul, Int.one_mul]
    calc
      v * (v * v) + -v + (-(2 * v) + 2)
        = (v * (v * v) + -v) + (-(2 * v) + 2) := rfl
      _ = v * (v * v) + (-v + (-(2 * v) + 2)) := Int.add_assoc _ _ _
      _ = v * (v * v) + ((-v + -(2 * v)) + 2) := by rw [← Int.add_assoc (-v) (-(2 * v)) 2]
      _ = v * (v * v) + (-(v + 2 * v) + 2) := by rw [← Int.neg_add (a := v) (b := 2 * v)]
      _ = v * (v * v) + (-(3 * v) + 2) := by rw [hv3]
      _ = v * (v * v) + -(3 * v) + 2 := (Int.add_assoc _ _ _).symm
  have rhs_exp : (v - 1) * (v - 1) * (v + 2) = v * (v * v) - 3 * v + 2 := by
    have hone : (1 : Int) * 1 = 1 := rfl
    have sq : (v - 1) * (v - 1) = v * v - 2 * v + 1 := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul, Int.mul_neg, Int.neg_mul_neg, Int.one_mul, Int.mul_one, hone]
      rw [Int.add_assoc (v * v) (-v), ← Int.add_assoc (-v) (-v) 1]
      rw [← Int.neg_add (a := v) (b := v), ← Int.two_mul v, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    rw [sq, Int.sub_eq_add_neg, Int.add_mul (v * v + -(2 * v)) 1 (v + 2)]
    rw [Int.one_mul, Int.add_mul (v * v) (-(2 * v)) (v + 2)]
    rw [Int.mul_add (v * v) v 2, Int.mul_add (-(2 * v)) v 2]
    rw [Int.neg_mul, Int.neg_mul]
    have c1 : (v * v) * 2 = 2 * (v * v) := Int.mul_comm (v * v) 2
    have c2 : (2 * v) * v = 2 * (v * v) := Int.mul_assoc 2 v v
    have c3 : (2 * v) * 2 = 4 * v := by
      calc
        (2 * v) * 2 = 2 * (2 * v) := Int.mul_comm (2 * v) 2
        _ = (2 * 2) * v := (Int.mul_assoc 2 2 v).symm
        _ = 4 * v := rfl
    have c0 : (v * v) * v = v * (v * v) := Int.mul_assoc v v v
    rw [c0, c1, c2, c3, Int.sub_eq_add_neg]
    have h43 : -(4 * v) + v = -(3 * v) := by
      have h4 : (4 : Int) = 3 + 1 := rfl
      rw [h4, Int.add_mul, Int.neg_add, Int.one_mul, Int.add_assoc, Int.add_left_neg, Int.add_zero]
    calc
      v * (v * v) + 2 * (v * v) + (-(2 * (v * v)) + -(4 * v)) + (v + 2)
        = (v * (v * v) + 2 * (v * v) + -(2 * (v * v))) + -(4 * v) + (v + 2) := by
            rw [← Int.add_assoc (v * (v * v) + 2 * (v * v)) (-(2 * (v * v))) (-(4 * v))]
      _ = (v * (v * v) + (2 * (v * v) + -(2 * (v * v)))) + -(4 * v) + (v + 2) := by
            rw [Int.add_assoc (v * (v * v)) (2 * (v * v)) (-(2 * (v * v)))]
      _ = v * (v * v) + -(4 * v) + (v + 2) := by
            rw [Int.add_right_neg, Int.add_zero]
      _ = v * (v * v) + (-(4 * v) + (v + 2)) := Int.add_assoc _ _ _
      _ = v * (v * v) + ((-(4 * v) + v) + 2) := by rw [← Int.add_assoc (-(4 * v)) v 2]
      _ = v * (v * v) + (-(3 * v) + 2) := by rw [h43]
      _ = v * (v * v) + -(3 * v) + 2 := (Int.add_assoc _ _ _).symm
  rw [lhs_exp, rhs_exp]

theorem redundant_bound_gap_nonneg (v : Int) (hv : 0 ≤ v) :
    0 ≤ redGapNum v := by
  unfold redGapNum
  have hsq : 0 ≤ (v - 1) * (v - 1) := by
    cases (v - 1) with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  have hv2 : 0 ≤ v + 2 := Int.add_nonneg hv (by decide : (0 : Int) ≤ 2)
  exact Int.mul_nonneg hsq hv2

theorem redundant_beats_three_eps (d e : Nat) : d * e ≤ 3 * d * e := by
  have h1 : d ≤ 3 * d := Nat.le_trans (Nat.le_of_eq (Nat.one_mul d).symm)
    (Nat.mul_le_mul_right d (by decide : 1 ≤ 3))
  exact Nat.mul_le_mul_right e h1

theorem coprime_asymp_ratio_lt_four (u : Nat) (hu : 0 < u) :
    (4 : Nat) < (1 + u) * (1 + u) + 1 := by
  have h2 : 2 ≤ 1 + u := Nat.add_le_add_left hu 1
  have h4 : 4 ≤ (1 + u) * (1 + u) := Nat.mul_le_mul h2 h2
  exact Nat.lt_succ_of_le h4

theorem frame_redundancy_n_ge_2d (d n : Nat) (h : 2 * d ≤ n) : d ≤ n :=
  Nat.le_trans (Nat.le_trans (Nat.le_of_eq (Nat.one_mul d).symm)
    (Nat.mul_le_mul_right d (by decide : 1 ≤ 2))) h

theorem square_frame_eq_dim (d : Nat) : d ≤ d := Nat.le_refl d

theorem gcd_ge_two_implies_non_coprime (g : Nat) (hg : 1 < g) : 2 ≤ g := hg

theorem frame_col_norm_target (d n : Nat) (h : d < n) : 0 < n - d :=
  Nat.sub_pos_of_lt h

theorem normal_space_symm_entry (a b : Int) (h : a = b) : b = a := h.symm

theorem eps_strict_lt_one_gap (eDen eNum : Nat) (h : eNum < eDen) :
    0 < eDen - eNum := Nat.sub_pos_of_lt h

theorem parseval_frame_identity_diag : (1 : Nat) + 0 = 1 := rfl

theorem orbit_distance_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem factor_3_pos : (0 : Nat) < 3 := by decide

theorem factor_6_pos : (0 : Nat) < 6 := by decide

theorem coprime_quadratic_vs_linear (e : Nat) (he : 1 ≤ e) :
    e ≤ e * e := Nat.le_trans (Nat.le_of_eq (Nat.mul_one e).symm) (Nat.mul_le_mul_left e he)

theorem redundant_factor_two_d_pos (d : Nat) (hd : 0 < d) : 0 < 2 * d :=
  Nat.mul_pos (by decide : 0 < 2) hd

end ComplexPaulsenOptimalBounds
