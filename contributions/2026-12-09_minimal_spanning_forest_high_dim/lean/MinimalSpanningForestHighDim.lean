-- MinimalSpanningForestHighDim.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09960

namespace MinimalSpanningForestHighDim

def mfExp (d : Int) : Int := 2 - d

def invGreenExp (d : Int) : Int := 4 - d

def msfTreeExp (d : Int) : Int := 6 - d

def kernelDecayPow (d i : Int) : Int := d - i

def triangleMargin (d : Int) : Int := 2 * d - 6

theorem invGreenExp_eq_mf_plus_2 (d : Int) :
    invGreenExp d = mfExp d + 2 := by
  dsimp [invGreenExp, mfExp]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h4 : (4 : Int) = 2 + 2 := rfl
  rw [h4]
  ac_rfl

theorem msfTreeExp_eq_green_plus_2 (d : Int) :
    msfTreeExp d = invGreenExp d + 2 := by
  dsimp [msfTreeExp, invGreenExp]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h6 : (6 : Int) = 4 + 2 := rfl
  rw [h6]
  ac_rfl

theorem msfTreeExp_eq_mf_plus_4 (d : Int) :
    msfTreeExp d = mfExp d + 4 := by
  rw [msfTreeExp_eq_green_plus_2, invGreenExp_eq_mf_plus_2, Int.add_assoc]
  rfl

theorem msfExp_hierarchy_ordered (d : Int) :
    mfExp d < invGreenExp d ∧ invGreenExp d < msfTreeExp d := by
  have h02 : (0 : Int) < 2 := by decide
  constructor
  · rw [invGreenExp_eq_mf_plus_2]
    simpa [Int.add_zero] using Int.add_lt_add_left h02 (mfExp d)
  · rw [msfTreeExp_eq_green_plus_2]
    simpa [Int.add_zero] using Int.add_lt_add_left h02 (invGreenExp d)

theorem mfExp_neg_for_high_dim (d : Int) (hd : 3 <= d) :
    mfExp d <= -1 := by
  dsimp [mfExp]
  rw [Int.sub_eq_add_neg]
  have hneg := Int.neg_le_neg hd
  have ha := Int.add_le_add_left hneg 2
  have c1 : (2 : Int) + -3 = -1 := rfl
  rw [c1] at ha
  exact ha

theorem msfTreeExp_neg_of_gt6 (d : Int) (hd : 7 <= d) :
    msfTreeExp d <= -1 := by
  dsimp [msfTreeExp]
  rw [Int.sub_eq_add_neg]
  have ha := Int.add_le_add_left (Int.neg_le_neg hd) 6
  have c1 : (6 : Int) + -7 = -1 := rfl
  rw [c1] at ha
  exact ha

theorem d_ge_11_msf_gap_ge_5 (d : Int) (hd : 11 <= d) :
    5 <= d - 6 := by
  have ha := Int.add_le_add_right hd (-6)
  have c5 : (11 : Int) + -6 = 5 := rfl
  rw [c5] at ha
  rw [Int.sub_eq_add_neg]
  exact ha

theorem kernelDecayPow_positive (d i : Int) (h : i < d) :
    0 < kernelDecayPow d i :=
  Int.sub_pos.mpr h

theorem kernelDecayPow_conv_balance (d i j : Int) :
    kernelDecayPow d i + kernelDecayPow d j - d = kernelDecayPow d (i + j) := by
  dsimp [kernelDecayPow]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have ha : d + -i + (d + -j) + -d = (d + -d) + (d + (-i + -j)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem triangleMargin_gt6_of_d_gt6 (d : Int) (hd : 6 < d) :
    6 < triangleMargin d := by
  dsimp [triangleMargin]
  have h2d : 12 < 2 * d := Int.mul_lt_mul_of_pos_left hd (by decide : (0 : Int) < 2)
  have ha := Int.add_lt_add_right h2d (-6)
  rw [← Int.sub_eq_add_neg] at ha
  exact ha

theorem mf_conv_4_plus_2_dim11 : kernelDecayPow 11 4 = 7 := rfl

theorem msf_dim11_tree_decay : msfTreeExp 11 = -5 := rfl

theorem msf_dim7_tree_decay : msfTreeExp 7 = -1 := rfl

theorem arm_poly_ub_den_pos (u : Int) (hu : 0 <= u) :
    0 < 2 + 2 * u + u * u := by
  have h1 : 0 <= 2 * u := Int.mul_nonneg (by decide) hu
  have h2 : 0 <= u * u := Int.mul_nonneg hu hu
  have hs := Int.add_nonneg h1 h2
  have ha := Int.add_le_add_left hs 2
  rw [Int.add_zero, ← Int.add_assoc] at ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) ha

theorem pioneer_edge_bound_monotone (c1 c2 : Int) (h : c1 <= c2) :
    c1 - c1 <= c2 - c1 :=
  Int.sub_nonneg.mpr h |> fun hz => by rwa [Int.sub_self]

theorem mfExp_antitone (d1 d2 : Int) (hd : d1 <= d2) :
    mfExp d2 <= mfExp d1 := by
  dsimp [mfExp]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hd) 2

theorem invasion_green_antitone (d1 d2 : Int) (hd : d1 <= d2) :
    invGreenExp d2 <= invGreenExp d1 := by
  dsimp [invGreenExp]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hd) 4

theorem tree_volume_radius_step (r : Int) (hr : 0 <= r) :
    r <= 2 * r := by
  have c2 : 2 * r = r + r := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul]
  rw [c2]
  simpa [Int.add_zero] using Int.add_le_add_left hr r

theorem triangleMargin_step (d : Int) :
    triangleMargin (d + 1) - triangleMargin d = 2 := by
  dsimp [triangleMargin]
  rw [Int.mul_add, Int.mul_one]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 2 * d + 2 + -6 + (-(2 * d) + 6) = (2 * d + -(2 * d)) + (-6 + 6) + 2 := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.zero_add, Int.zero_add]

theorem d11_triangle_margin_value : triangleMargin 11 = 16 := rfl

end MinimalSpanningForestHighDim
