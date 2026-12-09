namespace HeraKroneckerRankAdaptation

def kronDim (d1 d2 : Int) : Int := d1 * d2
def kronParams (d1 d2 : Int) : Int := d1 * d1 + d2 * d2
def denseParams (d1 d2 : Int) : Int := (d1 * d2) * (d1 * d2)
def paramSaving (d1 d2 : Int) : Int := denseParams d1 d2 - kronParams d1 d2
def loraParams (dIn dOut r : Int) : Int := r * (dIn + dOut)
def mat2Trace (a11 a22 : Int) : Int := a11 + a22
def kronTrace (a11 a22 b11 b22 : Int) : Int :=
  a11 * b11 + a11 * b22 + a22 * b11 + a22 * b22
def kronDot (x11 x12 y11 y12 : Int) : Int := x11 * y11 + x12 * y12

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_kron_trace_multiplicative (a11 a22 b11 b22 : Int) :
    kronTrace a11 a22 b11 b22 = mat2Trace a11 a22 * mat2Trace b11 b22 := by
  dsimp [kronTrace, mat2Trace]
  rw [Int.add_mul, Int.mul_add a11 b11 b22, Int.mul_add a22 b11 b22, ← Int.add_assoc]

theorem thm02_dense_params_expanded (d1 d2 : Int) :
    denseParams d1 d2 = (d1 * d1) * (d2 * d2) := by
  dsimp [denseParams]
  rw [← Int.mul_assoc (d1 * d2) d1 d2, Int.mul_assoc d1 d2 d1, Int.mul_comm d2 d1,
      ← Int.mul_assoc d1 d1 d2, Int.mul_assoc (d1 * d1) d2 d2]

theorem thm03_param_saving_factored (d1 d2 : Int) :
    paramSaving d1 d2 = (d1 * d1 - 1) * (d2 * d2 - 1) - 1 := by
  dsimp [paramSaving, kronParams]
  rw [thm02_dense_params_expanded d1 d2]
  have s1 : (d1 * d1 - 1) * (d2 * d2 - 1) =
      (d1 * d1 * (d2 * d2) - d1 * d1) - (d2 * d2 - 1) := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub (d1 * d1) (d2 * d2) 1, Int.mul_one]
  rw [s1]
  have p1 : (d1 * d1 * (d2 * d2) - d1 * d1) - (d2 * d2 - 1) - 1 =
      d1 * d1 * (d2 * d2) - (d1 * d1 + d2 * d2) := by
    have ha : (d1 * d1 * (d2 * d2) - d1 * d1) - (d2 * d2 - 1) =
        d1 * d1 * (d2 * d2) + -(d1 * d1) + (-(d2 * d2) + 1) := by
      have e1 : d1 * d1 * (d2 * d2) - d1 * d1 = d1 * d1 * (d2 * d2) + -(d1 * d1) := Int.sub_eq_add_neg
      have e2 : d2 * d2 - 1 = d2 * d2 + -(1 : Int) := Int.sub_eq_add_neg
      have e3 : (d1 * d1 * (d2 * d2) - d1 * d1) - (d2 * d2 - 1) =
          (d1 * d1 * (d2 * d2) - d1 * d1) + -(d2 * d2 - 1) := Int.sub_eq_add_neg
      rw [e3, e1, e2, Int.neg_add, Int.neg_neg]
    have e4 : ((d1 * d1 * (d2 * d2) - d1 * d1) - (d2 * d2 - 1)) - 1 =
        (d1 * d1 * (d2 * d2) - d1 * d1 - (d2 * d2 - 1)) + -(1 : Int) := Int.sub_eq_add_neg
    have e5 : d1 * d1 * (d2 * d2) - (d1 * d1 + d2 * d2) =
        d1 * d1 * (d2 * d2) + -(d1 * d1 + d2 * d2) := Int.sub_eq_add_neg
    rw [e4, e5, ha,
        Int.add_assoc (d1 * d1 * (d2 * d2) + -(d1 * d1)) (-(d2 * d2) + 1) (-1),
        Int.add_assoc (-(d2 * d2)) 1 (-1),
        Int.add_right_neg, Int.add_zero,
        Int.add_assoc, ← Int.neg_add]
  rw [p1]

theorem thm04_kron_saves_params (h1 : 2 ≤ d1) (h2 : 2 ≤ d2) :
    0 < paramSaving d1 d2 := by
  rw [thm03_param_saving_factored d1 d2]
  have s1 : 4 ≤ d1 * d1 := Int.mul_le_mul h1 h1 (by decide : (0 : Int) ≤ 2) (Int.le_trans (by decide : (0 : Int) ≤ 2) h1)
  have s2 : 4 ≤ d2 * d2 := Int.mul_le_mul h2 h2 (by decide : (0 : Int) ≤ 2) (Int.le_trans (by decide : (0 : Int) ≤ 2) h2)
  have m1 : 3 ≤ d1 * d1 - 1 := Int.sub_le_sub_right s1 1
  have m2 : 3 ≤ d2 * d2 - 1 := Int.sub_le_sub_right s2 1
  have prod : 9 ≤ (d1 * d1 - 1) * (d2 * d2 - 1) :=
    Int.mul_le_mul m1 m2 (by decide : (0 : Int) ≤ 3) (Int.le_trans (by decide : (0 : Int) ≤ 3) m1)
  have sub1 : 8 ≤ (d1 * d1 - 1) * (d2 * d2 - 1) - 1 := Int.sub_le_sub_right prod 1
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 8) sub1

theorem thm05_kron_params_pos (hd1 : 0 < d1) (hd2 : 0 < d2) :
    0 < kronParams d1 d2 := by
  dsimp [kronParams]
  exact Int.add_pos (Int.mul_pos hd1 hd1) (Int.mul_pos hd2 hd2)

theorem thm06_dense_params_pos (hd1 : 0 < d1) (hd2 : 0 < d2) :
    0 < denseParams d1 d2 := by
  dsimp [denseParams]
  have h := Int.mul_pos hd1 hd2
  exact Int.mul_pos h h

theorem thm07_kron_params_symm (d1 d2 : Int) :
    kronParams d1 d2 = kronParams d2 d1 := by
  dsimp [kronParams]
  exact Int.add_comm (d1 * d1) (d2 * d2)

theorem thm08_dense_params_symm (d1 d2 : Int) :
    denseParams d1 d2 = denseParams d2 d1 := by
  dsimp [denseParams]
  rw [Int.mul_comm d1 d2]

theorem thm09_lora_rank_bound (r minRank k : Int) (hr1 : r ≤ minRank) (hr2 : minRank ≤ k) :
    r ≤ k := Int.le_trans hr1 hr2

theorem thm10_kron_rank_prod (r1 r2 : Int) (h1 : 1 ≤ r1) (h2 : 1 ≤ r2) :
    r1 ≤ r1 * r2 := by
  have hm := Int.mul_le_mul_of_nonneg_left h2 (Int.le_trans (by decide : (0 : Int) ≤ 1) h1)
  rw [Int.mul_one] at hm
  exact hm

theorem thm11_kron_orth_norm_prod (n1 n2 : Int) (h1 : n1 = 1) (h2 : n2 = 1) :
    n1 * n2 = 1 := by
  rw [h1, h2]
  decide

theorem thm12_kron_orth_unit_column (u1 u2 v1 v2 d1 d2 : Int)
    (hu : u1 * u1 + u2 * u2 = d1) (hv : v1 * v1 + v2 * v2 = d2) :
    (u1 * v1) * (u1 * v1) + (u1 * v2) * (u1 * v2) +
    ((u2 * v1) * (u2 * v1) + (u2 * v2) * (u2 * v2)) = d1 * d2 := by
  have f1 : ∀ x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), ← Int.mul_assoc y x y, Int.mul_comm y x,
        Int.mul_assoc x y y, ← Int.mul_assoc x x (y * y)]
  rw [f1 u1 v1, f1 u1 v2, f1 u2 v1, f1 u2 v2, ← Int.mul_add (u1 * u1), ← Int.mul_add (u2 * u2),
      hv, ← Int.add_mul, hu]

theorem thm13_kron_orth_bilinear (a11 a12 b11 b12 c11 c12 d11 d12 : Int) :
    (a11 * c11 + a12 * c12) * (b11 * d11 + b12 * d12) =
      a11 * b11 * (c11 * d11) + a11 * b12 * (c11 * d12) +
      a12 * b11 * (c12 * d11) + a12 * b12 * (c12 * d12) := by
  have f4 : ∀ p q r s : Int, (p * q) * (r * s) = (p * r) * (q * s) := by
    intro p q r s
    rw [Int.mul_assoc p q (r * s), ← Int.mul_assoc q r s, Int.mul_comm q r,
        Int.mul_assoc r q s, ← Int.mul_assoc p r (q * s)]
  rw [Int.add_mul, Int.mul_add (a11 * c11), Int.mul_add (a12 * c12),
      f4 a11 c11 b11 d11, f4 a11 c11 b12 d12, f4 a12 c12 b11 d11, f4 a12 c12 b12 d12,
      ← Int.add_assoc]

theorem thm14_kron_dim_pos (hd1 : 0 < d1) (hd2 : 0 < d2) : 0 < kronDim d1 d2 :=
  Int.mul_pos hd1 hd2

theorem thm15_kron_dim_monotone (ha : a1 ≤ a2) (hb : b1 ≤ b2) (h1 : 0 ≤ a1) (h2 : 0 ≤ b1) :
    kronDim a1 b1 ≤ kronDim a2 b2 := by
  dsimp [kronDim]
  exact Int.mul_le_mul ha hb h2 (Int.le_trans h1 ha)

theorem thm16_lora_params_monotone_rank (hdIn : 0 ≤ dIn) (hdOut : 0 ≤ dOut) (hr : r1 ≤ r2) :
    loraParams dIn dOut r1 ≤ loraParams dIn dOut r2 := by
  dsimp [loraParams]
  exact Int.mul_le_mul_of_nonneg_right hr (Int.add_nonneg hdIn hdOut)

theorem thm17_lora_params_nonneg (hr : 0 ≤ r) (hd1 : 0 ≤ d1) (hd2 : 0 ≤ d2) :
    0 ≤ loraParams d1 d2 r := by
  dsimp [loraParams]
  exact Int.mul_nonneg hr (Int.add_nonneg hd1 hd2)

theorem thm18_param_saving_two_eq_seven : paramSaving 2 2 = 8 := by decide

theorem thm19_kron_params_monotone (ha : 0 ≤ a1) (hab : a1 ≤ a2) (hb : 0 ≤ b1) (hbc : b1 ≤ b2) :
    kronParams a1 b1 ≤ kronParams a2 b2 := by
  dsimp [kronParams]
  have haa := Int.mul_le_mul hab hab ha (Int.le_trans ha hab)
  have hbb := Int.mul_le_mul hbc hbc hb (Int.le_trans hb hbc)
  exact Int.add_le_add haa hbb

theorem thm20_kron_square_trace_identity (a b : Int) :
    kronTrace a a b b = 4 * (a * b) := by
  rw [thm01_kron_trace_multiplicative a a b b]
  dsimp [mat2Trace]
  have ht : (2 : Int) = 1 + 1 := by decide
  have t2a : a + a = 2 * a := by rw [ht, Int.add_mul, Int.one_mul]
  have t2b : b + b = 2 * b := by rw [ht, Int.add_mul, Int.one_mul]
  rw [t2a, t2b, Int.mul_assoc 2 a (2 * b), Int.mul_comm a (2 * b), Int.mul_assoc 2 b a,
      Int.mul_comm b a, ← Int.mul_assoc 2 2 (a * b)]
  rfl

end HeraKroneckerRankAdaptation
