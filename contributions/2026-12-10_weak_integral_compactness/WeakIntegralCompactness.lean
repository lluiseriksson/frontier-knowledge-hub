namespace WeakIntegralCompactness

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem triangle_weak_integral_two (a b am bm : Int)
    (ha : a <= am) (hb : b <= bm) :
    a + b <= am + bm :=
  Int.add_le_add ha hb

theorem integral_dominating_majorant (s d : Int) (h : s <= d) :
    0 <= d - s :=
  Int.sub_nonneg_of_le h

theorem bmo_zero_mean_cube (b1 b2 bavg : Int)
    (h : b1 + b2 = 2 * bavg) :
    (b1 - bavg) + (b2 - bavg) = 0 := by
  simp only [Int.sub_eq_add_neg]
  rw [Int.two_mul] at h
  have g : b1 + -bavg + (b2 + -bavg) = (b1 + b2) + (-bavg + -bavg) := by ac_rfl
  rw [g, h]
  have g2 : bavg + bavg + (-bavg + -bavg) = (bavg + -bavg) + (bavg + -bavg) := by ac_rfl
  rw [g2, Int.add_right_neg, Int.add_zero]

theorem conjugate_holder_identity (p q : Int)
    (h : p + q = p * q) :
    p * q - p = q := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem commutator_algebraic_antisym (b x : Int) :
    b * x - x * b = 0 := by
  rw [Int.mul_comm x b, Int.sub_self]

theorem calderon_zygmund_size_bound (k c d : Int) (h : k * d <= c) :
    0 <= c - k * d :=
  Int.sub_nonneg_of_le h

theorem operator_norm_subadditive (t1 t2 t12 : Int) (h : t12 <= t1 + t2) :
    0 <= t1 + t2 - t12 :=
  Int.sub_nonneg_of_le h

theorem measure_weight_nonneg (w : Int) (_hw : 0 <= w) :
    0 <= w * w :=
  sq_nonneg w

theorem banach_pairing_bilinear_left (a1 a2 b : Int) :
    (a1 + a2) * b = a1 * b + a2 * b :=
  Int.add_mul a1 a2 b

theorem dense_subspace_inclusion (n1 n2 : Nat) (h : n1 <= n2) :
    n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

theorem finite_rank_approx_dim (r : Nat) : 0 < r + 1 := Nat.zero_lt_succ r

theorem bloom_weight_exponent_pos (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < p * q :=
  Int.mul_pos hp hq

theorem muckenhoupt_weight_product (u l : Int) (hu : 0 < u) (hl : 0 < l) :
    0 < u * l :=
  Int.mul_pos hu hl

theorem weak_convergence_gap (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem kernel_smoothness_symmetric (dx dy : Int) :
    (dx - dy) * (dx - dy) = (dy - dx) * (dy - dx) := by
  have g : dx - dy = -(dy - dx) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [g]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem sharp_maximal_nonneg (_f m : Int) (h : 0 <= m) :
    0 <= m + 0 := by
  rw [Int.add_zero]
  exact h

theorem dunford_pettis_equiintegrable (eps : Int) (h : 0 < eps) :
    0 <= eps :=
  Int.le_of_lt h

theorem dual_pairing_zero_left (y : Int) : 0 * y = 0 := Int.zero_mul y

theorem kernel_dimension_positive (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem sublinear_iteration_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end WeakIntegralCompactness
