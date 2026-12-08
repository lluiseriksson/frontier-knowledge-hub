/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11365 — Model-Aware Rate-Distortion Benchmarks
-/

namespace ModelAwareRateDistortion

def gibbsWeight (rPow lamEta : Nat) : Nat := rPow * (2 ^ lamEta)

def activeContrastCount (m : Nat) : Nat := m - 1

def hammingDistNum (denom hitSum : Nat) : Nat := denom - hitSum

def gibbsRatioPow (lam e1 e2 : Nat) : Nat := 2 ^ (lam * (e1 - e2))

theorem gibbs_weight_pos {r l : Nat} (hr : 1 ≤ r) :
    1 ≤ gibbsWeight r l := by
  dsimp [gibbsWeight]
  exact Nat.mul_le_mul hr (Nat.pow_pos (by decide : 0 < 2))

theorem gibbs_weight_mono_r {r1 r2 l : Nat} (hr : r1 ≤ r2) :
    gibbsWeight r1 l ≤ gibbsWeight r2 l := Nat.mul_le_mul_right (2 ^ l) hr

theorem gibbs_weight_mono_eta {r l1 l2 : Nat} (hl : l1 ≤ l2) :
    gibbsWeight r l1 ≤ gibbsWeight r l2 := by
  dsimp [gibbsWeight]
  exact Nat.mul_le_mul_left r (Nat.pow_le_pow_right (by decide : 0 < 2) hl)

theorem active_contrast_reconstruct (m : Nat) (hm : 1 ≤ m) :
    activeContrastCount m + 1 = m := by
  dsimp [activeContrastCount]
  exact Nat.sub_add_cancel hm

theorem active_contrast_mono {m1 m2 : Nat} (h : m1 ≤ m2) :
    activeContrastCount m1 ≤ activeContrastCount m2 := Nat.sub_le_sub_right h 1

theorem hamming_dist_le_one (denom hitSum : Nat) :
    hammingDistNum denom hitSum ≤ denom := Nat.sub_le denom hitSum

theorem hamming_dist_anti_hit {d h1 h2 : Nat} (hh : h1 ≤ h2) :
    hammingDistNum d h2 ≤ hammingDistNum d h1 := Nat.sub_le_sub_left hh d

theorem hamming_zero_perfect_hit (d : Nat) :
    hammingDistNum d d = 0 := Nat.sub_self d

theorem gibbs_ratio_add_exp (lam a b c : Nat) (hab : b ≤ a) (hbc : c ≤ b) :
    gibbsRatioPow lam a c = gibbsRatioPow lam a b * gibbsRatioPow lam b c := by
  dsimp [gibbsRatioPow]
  rw [← Nat.pow_add 2 (lam * (a - b)) (lam * (b - c))]
  rw [← Nat.mul_add lam (a - b) (b - c)]
  have hsub : a - b + (b - c) = a - c := by
    calc
      a - b + (b - c) = (a - b + b) - c := (Nat.add_sub_assoc hbc (a - b)).symm
      _ = a - c := by rw [Nat.sub_add_cancel hab]
  rw [hsub]

theorem gibbs_ratio_self_one (lam e : Nat) :
    gibbsRatioPow lam e e = 1 := by
  dsimp [gibbsRatioPow]
  rw [Nat.sub_self]
  rfl

theorem rate_distortion_convex_sum_symm (r1 r2 : Nat) :
    r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem operating_point_m3_contrasts :
    activeContrastCount 3 = 2 := rfl

theorem gibbs_dyadic_lam1_eta2_witness :
    gibbsWeight 3 2 = 12 := rfl

theorem gibbs_dyadic_lam2_eta2_witness :
    gibbsRatioPow 2 2 1 = 4 := rfl

theorem distortion_lagrange_objective_mono {r d1 d2 lam : Nat} (h : d1 ≤ d2) :
    r + lam * d1 ≤ r + lam * d2 := Nat.add_le_add_left (Nat.mul_le_mul_left lam h) r

theorem marginal_simplex_sum_witness :
    3 + 2 + 1 = 6 := rfl

theorem partition_function_dominates_single (w rest : Nat) :
    w ≤ w + rest := Nat.le_add_right w rest

theorem operating_point_full_support_pos (m : Nat) (hm : 1 ≤ m) :
    0 < m := hm

theorem log_contrast_zero_diff (lam : Nat) :
    lam * 0 = 0 := rfl

theorem hamming_witness_seven_eighths :
    hammingDistNum 8 7 = 1 := rfl

end ModelAwareRateDistortion
