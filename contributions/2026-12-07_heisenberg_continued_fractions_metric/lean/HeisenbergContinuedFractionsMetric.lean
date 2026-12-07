namespace HeisenbergContinuedFractionsMetric

def gaussNormSq (a b : Nat) : Nat := a * a + b * b

def onePlusIMulNormSq (qa qb : Nat) : Nat :=
  gaussNormSq (qa - qb) (qa + qb)

def denomGrowthLowerSq (n : Nat) : Nat := 2 ^ n

def betaAsymptoticConst (rSq : Nat) : Nat := 16 * rSq

def siegelReFromNorm (a b : Nat) : Nat := gaussNormSq a b / 2

def koranyiNormFourth (x y z : Nat) : Nat := (x * x + y * y) ^ 2 + 16 * z * z

theorem norm_sq_symm (a b : Nat) : gaussNormSq a b = gaussNormSq b a := by
  unfold gaussNormSq
  exact Nat.add_comm (a * a) (b * b)

theorem norm_sq_zero : gaussNormSq 0 0 = 0 := rfl

theorem norm_sq_one_plus_i : gaussNormSq 1 1 = 2 := rfl

theorem mul_one_plus_i_norm_sq_diag (q : Nat) :
    gaussNormSq (2 * q) (2 * q) = 2 * (4 * q * q) := by
  unfold gaussNormSq
  have hsq : (2 * q) * (2 * q) = 4 * q * q := by
    rw [← Nat.mul_assoc (2 * q) 2 q, Nat.mul_comm (2 * q) 2, ← Nat.mul_assoc 2 2 q]
  rw [← Nat.two_mul ((2 * q) * (2 * q)), hsq]

theorem even_diag_norm_sq (a : Nat) : gaussNormSq a a = 2 * (a * a) := by
  unfold gaussNormSq
  rw [← Nat.two_mul (a * a)]

theorem even_diag_siegel_re (a : Nat) : siegelReFromNorm a a = a * a := by
  unfold siegelReFromNorm
  rw [even_diag_norm_sq a, Nat.mul_comm 2 (a * a), Nat.mul_div_cancel (a * a) (Nat.succ_pos 1)]

theorem even_pairs_norm_even (k m : Nat) :
    gaussNormSq (2 * k) (2 * m) = 4 * (k * k + m * m) := by
  unfold gaussNormSq
  have hk : (2 * k) * (2 * k) = 4 * (k * k) := by
    rw [← Nat.mul_assoc (2 * k) 2 k, Nat.mul_comm (2 * k) 2, ← Nat.mul_assoc 2 2 k]
    exact Nat.mul_assoc 4 k k
  have hm : (2 * m) * (2 * m) = 4 * (m * m) := by
    rw [← Nat.mul_assoc (2 * m) 2 m, Nat.mul_comm (2 * m) 2, ← Nat.mul_assoc 2 2 m]
    exact Nat.mul_assoc 4 m m
  rw [hk, hm, ← Nat.mul_add 4 (k * k) (m * m)]

theorem growth_lower_sq_pos (n : Nat) : 1 <= denomGrowthLowerSq n := by
  unfold denomGrowthLowerSq
  exact Nat.pow_pos (Nat.succ_pos 1)

theorem growth_lower_sq_step (n : Nat) :
    denomGrowthLowerSq (n + 1) = 2 * denomGrowthLowerSq n := by
  unfold denomGrowthLowerSq
  rw [Nat.pow_succ, Nat.mul_comm (2 ^ n) 2]

theorem growth_lower_sq_monotone (n m : Nat) (h : n <= m) :
    denomGrowthLowerSq n <= denomGrowthLowerSq m := by
  unfold denomGrowthLowerSq
  exact Nat.pow_le_pow_right (Nat.succ_pos 1) h

theorem growth_lower_sq_strict_succ (n : Nat) :
    denomGrowthLowerSq n < denomGrowthLowerSq (n + 1) := by
  rw [growth_lower_sq_step n, Nat.two_mul]
  exact Nat.lt_add_of_pos_left (growth_lower_sq_pos n)

theorem growth_lower_sq_four : denomGrowthLowerSq 4 = 16 := rfl

theorem koranyi_fourth_ge_xy_fourth (x y z : Nat) :
    (x * x + y * y) ^ 2 <= koranyiNormFourth x y z :=
  Nat.le_add_right ((x * x + y * y) ^ 2) (16 * z * z)

theorem koranyi_fourth_ge_z_term (x y z : Nat) :
    16 * z * z <= koranyiNormFourth x y z :=
  Nat.le_add_left (16 * z * z) ((x * x + y * y) ^ 2)

theorem beta_const_pos (rSq : Nat) (hr : 1 <= rSq) :
    16 <= betaAsymptoticConst rSq := by
  unfold betaAsymptoticConst
  exact Nat.le_mul_of_pos_right 16 hr

theorem beta_const_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    betaAsymptoticConst r1 <= betaAsymptoticConst r2 :=
  Nat.mul_le_mul_left 16 h

theorem rec_init_norm_qminus2 : gaussNormSq 1 0 = 1 := rfl

theorem rec_init_norm_qminus1 : gaussNormSq 0 0 = 0 := rfl

theorem step1_det_pair_unit : 1 * 1 - 0 * 0 = 1 := rfl

theorem koranyi_unit_point : koranyiNormFourth 1 1 0 = 4 := rfl

end HeisenbergContinuedFractionsMetric
