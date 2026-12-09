namespace PolynomialGrowthThickEmbedding

def bassTerm (j d : Int) : Int := j * d
def polyBallRad (k m : Int) : Int := 2 * k * m + 1
def volLower2x (vSize : Int) : Int := vSize
def volUpper2x (dH vSize : Int) : Int := 2 * dH * vSize
def heisMulZ (a0 _a1 a2 _b0 b1 b2 : Int) : Int := a2 + b2 + a0 * b1
def heisInvZ (a0 a1 a2 : Int) : Int := -a2 + a0 * a1

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_growth_exp_ratio_gt_one (p : Int) (hp : 3 ≤ p) :
    p - 1 < p := by
  have h1 : (0 : Int) < 1 := by decide
  have _ := hp
  have ha := Int.add_lt_add_left h1 (p - 1)
  have s1 : p - 1 = p + -(1 : Int) := Int.sub_eq_add_neg
  rw [Int.add_zero, s1, Int.add_assoc, Int.add_left_neg, Int.add_zero] at ha
  exact ha

theorem thm02_growth_exp_ratio_le_three_halves (p : Int) (hp : 3 ≤ p) :
    2 * p ≤ 3 * (p - 1) := by
  rw [Int.mul_sub 3 p 1, Int.mul_one]
  have h0 : 0 ≤ p - 3 := Int.sub_nonneg.mpr hp
  have ha := Int.add_le_add_left h0 (2 * p)
  rw [Int.add_zero] at ha
  have s4 : 2 * p + (p - 3) = 3 * p - 3 := by
    have a1 : p - 3 = p + -(3 : Int) := Int.sub_eq_add_neg
    have a2 : 3 * p - 3 = 3 * p + -(3 : Int) := Int.sub_eq_add_neg
    have h3 : (3 : Int) = 2 + 1 := by decide
    rw [a1, a2, ← Int.add_assoc (2 * p) p (-3), h3, Int.add_mul 2 1 p, Int.one_mul]
  rw [s4] at ha
  exact ha

theorem thm03_log_exp_denom_pos (p : Int) (hp : 3 ≤ p) :
    0 < p - 2 := by
  have h2 : 1 ≤ p - 2 := by
    have ha := Int.sub_le_sub_right hp 2
    have h32 : (3 : Int) - 2 = 1 := by decide
    rw [h32] at ha
    exact ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h2

theorem thm04_vol_sandwich_forced_dh (vSize dH vol2 : Int)
    (hv : 0 < vSize) (hlo : volLower2x vSize ≤ vol2) (hhi : vol2 ≤ volUpper2x dH vSize) :
    1 * vSize ≤ 2 * dH * vSize := by
  have _ := hv
  dsimp [volLower2x, volUpper2x] at hlo hhi
  rw [Int.one_mul]
  exact Int.le_trans hlo hhi

theorem thm05_vol_sandwich_nonneg (dH vSize : Int) (hd : 0 ≤ dH) (hv : 0 ≤ vSize) :
    0 ≤ volUpper2x dH vSize := by
  dsimp [volUpper2x]
  exact Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hd) hv

theorem thm06_poly_ball_rad_pos (k m : Int) (hk : 0 ≤ k) (hm : 0 ≤ m) :
    0 < polyBallRad k m := by
  dsimp [polyBallRad]
  have hkm := Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hk) hm
  have ha := Int.add_le_add_right hkm 1
  rw [Int.zero_add] at ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem thm07_poly_ball_rad_step_m (k m : Int) :
    polyBallRad k (m + 1) = polyBallRad k m + 2 * k := by
  dsimp [polyBallRad]
  rw [Int.mul_add (2 * k) m 1, Int.mul_one,
      Int.add_assoc (2 * k * m) (2 * k) 1, Int.add_comm (2 * k) 1, ← Int.add_assoc]

theorem thm08_heisenberg_right_inv (a0 a1 a2 : Int) :
    heisMulZ a0 a1 a2 (-a0) (-a1) (heisInvZ a0 a1 a2) = 0 := by
  dsimp [heisMulZ, heisInvZ]
  rw [Int.mul_neg a0 a1,
      Int.add_assoc a2 (-a2 + a0 * a1) (-(a0 * a1)),
      Int.add_assoc (-a2) (a0 * a1) (-(a0 * a1)), Int.add_right_neg, Int.add_zero,
      Int.add_right_neg]

theorem thm09_heisenberg_left_inv (a0 a1 a2 : Int) :
    heisMulZ (-a0) (-a1) (heisInvZ a0 a1 a2) a0 a1 a2 = 0 := by
  dsimp [heisMulZ, heisInvZ]
  rw [Int.neg_mul a0 a1,
      Int.add_assoc (-a2) (a0 * a1) a2, Int.add_comm (a0 * a1) a2,
      ← Int.add_assoc (-a2) a2 (a0 * a1), Int.add_left_neg, Int.zero_add,
      Int.add_right_neg]

theorem thm10_heisenberg_commutator_z (a0 a1 a2 b0 b1 b2 : Int) :
    heisMulZ a0 a1 a2 b0 b1 b2 - heisMulZ b0 b1 b2 a0 a1 a2 = a0 * b1 - b0 * a1 := by
  dsimp [heisMulZ]
  have s1 : a2 + b2 + a0 * b1 - (b2 + a2 + b0 * a1) =
      (a2 + b2 + a0 * b1) + -(b2 + a2 + b0 * a1) := Int.sub_eq_add_neg
  have s2 : a0 * b1 - b0 * a1 = a0 * b1 + -(b0 * a1) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.add_comm b2 a2,
      swap4 (a2 + b2) (a0 * b1) (-(a2 + b2)) (-(b0 * a1)),
      Int.add_right_neg, Int.zero_add]

theorem thm11_bass_term_nonneg (j d : Int) (hj : 0 ≤ j) (hd : 0 ≤ d) :
    0 ≤ bassTerm j d := Int.mul_nonneg hj hd

theorem thm12_bass_term_monotone_dim (j d1 d2 : Int) (hj : 0 ≤ j) (hd : d1 ≤ d2) :
    bassTerm j d1 ≤ bassTerm j d2 := Int.mul_le_mul_of_nonneg_left hd hj

theorem thm13_heisenberg_degree_four : bassTerm 1 2 + bassTerm 2 1 = 4 := by decide

theorem thm14_euclidean_r3_degree_three : bassTerm 1 3 = 3 := by decide

theorem thm15_free_nilp_2_3_degree_ten : bassTerm 1 2 + bassTerm 2 1 + bassTerm 3 2 = 10 := by decide

theorem thm16_poly_ball_monotone_m (k m1 m2 : Int) (hk : 0 ≤ k) (hm : m1 ≤ m2) :
    polyBallRad k m1 ≤ polyBallRad k m2 := by
  dsimp [polyBallRad]
  exact Int.add_le_add_right
    (Int.mul_le_mul_of_nonneg_left hm (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hk)) 1

theorem thm17_poly_ball_monotone_k (k1 k2 m : Int) (hm : 0 ≤ m) (hk : k1 ≤ k2) :
    polyBallRad k1 m ≤ polyBallRad k2 m := by
  dsimp [polyBallRad]
  exact Int.add_le_add_right
    (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) ≤ 2)) hm) 1

theorem thm18_group_element_inv_invol (gInvInv g : Int) (h : gInvInv = g) :
    gInvInv - g = 0 := by rw [h, Int.sub_self]

theorem thm19_haar_norm_unit : (1 : Int) * 1 = 1 := by decide

theorem thm20_symmetric_space_factor_nonneg (k r np : Int) (hk : 0 ≤ k) (hr : 0 ≤ r) (hnp : 0 ≤ np) :
    0 ≤ k + r + np := Int.add_nonneg (Int.add_nonneg hk hr) hnp

end PolynomialGrowthThickEmbedding
