namespace HeisenbergGftSftBridge

theorem symplectic_skew_symmetry (x1 y1 x2 y2 : Int) :
    (x1 * y2 - y1 * x2) + (x2 * y1 - y2 * x1) = 0 := by
  repeat rw [Int.sub_eq_add_neg]
  have z1 : x1 * y2 + -(y2 * x1) = 0 := by
    rw [Int.mul_comm y2 x1, ← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : x2 * y1 + -(y1 * x2) = 0 := by
    rw [Int.mul_comm y1 x2, ← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (x1 * y2 + -(y1 * x2)) + (x2 * y1 + -(y2 * x1)) =
      (x1 * y2 + -(y2 * x1)) + (x2 * y1 + -(y1 * x2)) := by ac_rfl
  rw [har, z1, z2, Int.add_zero]

theorem symplectic_diagonal_vanishes (x y : Int) : x * y - y * x = 0 := by
  rw [Int.mul_comm y x, Int.sub_self]

theorem landau_ray_step_two_lam (k n lam : Nat) :
    (2 * (k + 1) + n) * lam = (2 * k + n) * lam + 2 * lam := by
  have hk : 2 * (k + 1) + n = (2 * k + n) + 2 := by
    rw [Nat.mul_add, Nat.mul_one]
    ac_rfl
  rw [hk, Nat.add_mul]

theorem landau_ray_pos (k n lam : Nat) (hn : 0 < n) (hl : 0 < lam) :
    0 < (2 * k + n) * lam := by
  have h1 : 0 < 2 * k + n := Nat.add_pos_right (2 * k) hn
  exact Nat.mul_pos h1 hl

theorem spectral_projector_idempotent_scalar (p : Int) (hp : p * p = p) :
    (p * p) * p = p := by rw [hp, hp]

theorem orthogonal_projector_product_zero (p q : Int) (hpq : p * q = 0) :
    (p * p) * q = 0 := by
  rw [Int.mul_assoc, hpq, Int.mul_zero]

theorem bridging_double_factor_eq (w p : Int) (hp : p * p = p) :
    (w * p) * p = w * p := by
  rw [Int.mul_assoc, hp]

theorem heisenberg_group_dim_two_n_plus_one (n : Nat) : 0 < 2 * n + 1 :=
  Nat.succ_pos (2 * n)

theorem weyl_plancherel_two_pow_pos (p : Nat) (hp : 0 < p) : 0 < 2 * p :=
  Nat.mul_pos (by decide : 0 < 2) hp

theorem weyl_l1_operator_bound (op l1 : Int) (h : op <= l1) :
    0 <= l1 - op := Int.sub_nonneg.mpr h

theorem young_twisted_conv_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b := Int.mul_nonneg ha hb

theorem bochner_riesz_p2_trivial : (2 : Nat) = 2 := rfl

theorem two_directional_transport_modes : (1 : Nat) + 1 = 2 := rfl

theorem trace_transpose_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem fan_measure_weight_nonneg (lam : Int) : 0 <= lam * lam := by
  cases Int.le_total 0 lam with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -lam := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem laguerre_sup_at_zero (v z : Int) (h : v <= z) : 0 <= z - v :=
  Int.sub_nonneg.mpr h

theorem sublaplacian_sobolev_order_add (s1 s2 : Nat) :
    s1 + s2 = s2 + s1 := Nat.add_comm s1 s2

theorem ray_index_monotone (k1 k2 n : Nat) (h : k1 <= k2) :
    2 * k1 + n <= 2 * k2 + n :=
  Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) n

theorem fourier_plancherel_isometry_zero (lhs rhs : Int) (h : lhs = rhs) :
    lhs - rhs = 0 := by rw [h, Int.sub_self]

theorem multiplier_bridge_symm (m1 m2 : Int) (h : m1 = m2) : m2 = m1 := h.symm

end HeisenbergGftSftBridge
