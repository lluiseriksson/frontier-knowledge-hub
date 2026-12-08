namespace CoveringGenusModuliCurves

def arakelovMainGap (gb g : Int) : Int := 443 * gb - (3 * g + 439)

def codimCovNum (g r : Int) : Int := 2003 + (3 * g - 4 - r)

def uniruledDimCap (g k : Int) : Int := 3 * g - 4 - k

def brillNoetherRho (g r d : Int) : Int :=
  g - (r + 1) * (g - d + r)

theorem arakelov_elimination_identity (gb g : Int) :
    443 * gb - (3 * g + 439) = 3 * (gb - g) + (440 * (gb - 1) + 1) := by
  have h1 : (443 : Int) = 3 + 440 := rfl
  have h439 : (439 : Int) = 440 - 1 := rfl
  rw [h1, Int.add_mul, Int.mul_sub 3 gb g, Int.mul_sub 440 gb 1, Int.mul_one]
  rw [@Int.sub_eq_add_neg (3 * gb + 440 * gb) (3 * g + 439), Int.neg_add]
  rw [h439, @Int.sub_eq_add_neg 440 1, Int.neg_add, Int.neg_neg]
  rw [@Int.sub_eq_add_neg (3 * gb) (3 * g), @Int.sub_eq_add_neg (440 * gb) 440]
  rw [Int.add_left_comm (-(3 * g)) (-440) 1]
  rw [← Int.add_assoc (3 * gb + 440 * gb) (-440) (-(3 * g) + 1)]
  rw [Int.add_assoc (3 * gb) (440 * gb) (-440), Int.add_comm (3 * gb) (440 * gb + -440)]
  rw [Int.add_assoc (440 * gb + -440) (3 * gb) (-(3 * g) + 1)]
  rw [← Int.add_assoc (3 * gb) (-(3 * g)) 1, Int.add_comm (3 * gb + -(3 * g)) 1]
  rw [← Int.add_assoc (440 * gb + -440) 1 (3 * gb + -(3 * g))]
  exact Int.add_comm (440 * gb + -440 + 1) (3 * gb + -(3 * g))

theorem main_g140_exceeds_443 : 443 * 2 ≤ 3 * 140 + 439 + 443 := by decide

theorem main_g140_lower_strict_gt_1 : 443 < 3 * 140 + 439 := by decide

theorem main_monotone_in_g (g1 g2 : Int) (h : g1 ≤ g2) :
    3 * g1 + 439 ≤ 3 * g2 + 439 := by
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 3)) 439

theorem codim1_g1251_strict_gt_1 : 2003 < codimCovNum 1251 1 := by decide

theorem codim_uniruled_vs_pentagonal (g k : Int) (hk : k + 9 < g) :
    2 * g + 5 < uniruledDimCap g k := by
  unfold uniruledDimCap
  have hlt : 2 * g + 5 + (k + 4) < 3 * g := by
    have h3 : 2 * g + g = 3 * g := by
      have hm : (3 : Int) = 2 + 1 := rfl
      rw [hm, Int.add_mul, Int.one_mul]
    rw [← h3, Int.add_assoc (2 * g) 5 (k + 4), Int.add_comm 5 (k + 4), Int.add_assoc k 4 5]
    exact Int.add_lt_add_left hk (2 * g)
  have hr : (3 * g - 4 - k) = 3 * g - (k + 4) := by
    rw [@Int.sub_eq_add_neg (3 * g - 4) k, @Int.sub_eq_add_neg (3 * g) 4]
    rw [Int.add_assoc (3 * g) (-4) (-k), Int.add_comm (-4) (-k), ← @Int.neg_add k 4]
    exact (@Int.sub_eq_add_neg (3 * g) (k + 4)).symm
  rw [hr]
  have hsub : 2 * g + 5 + (k + 4) - (k + 4) < 3 * g - (k + 4) :=
    Int.sub_lt_sub_right hlt (k + 4)
  rw [Int.add_sub_cancel (2 * g + 5) (k + 4)] at hsub
  exact hsub

theorem brill_noether_odd_genus_minus_one (k : Int) :
    brillNoetherRho (2 * k - 1) 1 k = -1 := by
  unfold brillNoetherRho
  have h1 : (1 : Int) + 1 = 2 := rfl
  rw [h1]
  have hmid : 2 * k - 1 - k + 1 = k := by
    rw [@Int.sub_eq_add_neg (2 * k - 1) k, @Int.sub_eq_add_neg (2 * k) 1]
    rw [Int.add_assoc (2 * k) (-1) (-k), Int.add_comm (-1) (-k)]
    rw [← Int.add_assoc (2 * k) (-k) (-1), Int.add_assoc (2 * k + -k) (-1) 1]
    rw [Int.add_left_neg 1, Int.add_zero, Int.two_mul k]
    rw [Int.add_assoc k k (-k), Int.add_right_neg k, Int.add_zero]
  rw [hmid]
  rw [@Int.sub_eq_add_neg (2 * k - 1) (2 * k), @Int.sub_eq_add_neg (2 * k) 1]
  rw [Int.add_comm (2 * k) (-1), Int.add_assoc (-1) (2 * k) (-(2 * k))]
  rw [Int.add_right_neg (2 * k), Int.add_zero]

theorem pentagonal_dim_1251 : 2 * 1251 + 5 = 2507 := by rfl

theorem uniruled_cap_1251 : uniruledDimCap 1251 1 = 3748 := by rfl

theorem uniruled_exceeds_pentagonal_1251 : 2 * 1251 + 5 < uniruledDimCap 1251 1 := by decide

theorem landesman_litt_g20_sq : 20 + 1 < 20 * 20 := by decide

theorem arakelov_denom_sum : 3 + 440 = 443 := by rfl

theorem kodaira_spencer_denom_ratio : 2 * 220 = 440 := by rfl

theorem threshold_g1250_pos : (0 : Int) < 1250 := by decide

theorem codim_cov_monotone_g (g1 g2 r : Int) (h : g1 ≤ g2) :
    codimCovNum g1 r ≤ codimCovNum g2 r := by
  unfold codimCovNum
  have h3 : 3 * g1 ≤ 3 * g2 := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 3)
  exact Int.add_le_add_left (Int.sub_le_sub_right (Int.sub_le_sub_right h3 4) r) 2003

theorem codim_cov_antitone_r (g r1 r2 : Int) (h : r1 ≤ r2) :
    codimCovNum g r2 ≤ codimCovNum g r1 := by
  unfold codimCovNum
  exact Int.add_le_add_left (Int.sub_le_sub_left h (3 * g - 4)) 2003

theorem uniruled_cap_monotone_g (g1 g2 k : Int) (h : g1 ≤ g2) :
    uniruledDimCap g1 k ≤ uniruledDimCap g2 k := by
  unfold uniruledDimCap
  have h3 : 3 * g1 ≤ 3 * g2 := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 3)
  exact Int.sub_le_sub_right (Int.sub_le_sub_right h3 4) k

theorem asymptotic_slope_3_443 : 3 < 443 := by decide

theorem mod_g22_general_type : 22 < 24 := by decide

theorem moduli_dim_formula (g : Int) (h : 2 ≤ g) : 2 ≤ 3 * g - 3 := by
  have h1 : 6 ≤ 3 * g := by
    have : (3 : Int) * 2 ≤ 3 * g := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 3)
    exact this
  exact Int.le_trans (by decide : (2 : Int) ≤ 6 - 3) (Int.sub_le_sub_right h1 3)

end CoveringGenusModuliCurves
