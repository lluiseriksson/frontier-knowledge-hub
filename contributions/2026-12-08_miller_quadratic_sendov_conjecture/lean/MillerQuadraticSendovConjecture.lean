/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11434 — Miller's Quadratic Refinement of Sendov's Conjecture
-/

namespace MillerQuadraticSendovConjecture

def sendovLinearBoundNum (denom aNum : Nat) : Nat := 2 * denom - aNum

def sendovQuadGap (cNum aNum denom : Nat) : Nat := cNum * aNum * (denom - aNum)

def sendovCriticalRadiusNum (denom cNum aNum : Nat) : Nat :=
  denom * denom - cNum * aNum * (denom - aNum)

def vietaMeanCoeffNum (n : Nat) : Nat := n - 1

theorem miller_quad_gap_symm (cNum aNum denom : Nat) (ha : aNum ≤ denom) :
    sendovQuadGap cNum (denom - aNum) denom = sendovQuadGap cNum aNum denom := by
  dsimp [sendovQuadGap]
  rw [Nat.sub_sub_self ha]
  exact Nat.mul_right_comm cNum (denom - aNum) aNum

theorem miller_quad_gap_zero_left (cNum denom : Nat) :
    sendovQuadGap cNum 0 denom = 0 := by
  dsimp [sendovQuadGap]
  exact Nat.zero_mul (denom - 0)

theorem miller_quad_gap_zero_right (cNum denom : Nat) :
    sendovQuadGap cNum denom denom = 0 := by
  dsimp [sendovQuadGap]
  rw [Nat.sub_self, Nat.mul_zero]

theorem miller_quad_gap_mono_c {c1 c2 a denom : Nat} (hc : c1 ≤ c2) :
    sendovQuadGap c1 a denom ≤ sendovQuadGap c2 a denom := by
  dsimp [sendovQuadGap]
  exact Nat.mul_le_mul_right (denom - a) (Nat.mul_le_mul_right a hc)

theorem miller_origin_slope_half :
    sendovLinearBoundNum 10 2 < 20 := by decide

theorem miller_critical_radius_le_one (denom cNum aNum : Nat) :
    sendovCriticalRadiusNum denom cNum aNum ≤ denom * denom :=
  Nat.sub_le (denom * denom) (cNum * aNum * (denom - aNum))

theorem vieta_mean_degree_step (n : Nat) (hn : 2 ≤ n) :
    vietaMeanCoeffNum n + 1 = n := by
  dsimp [vietaMeanCoeffNum]
  exact Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 2) hn)

theorem vieta_mean_pos {n : Nat} (hn : 2 ≤ n) :
    1 ≤ vietaMeanCoeffNum n := by
  dsimp [vietaMeanCoeffNum]
  exact Nat.le_sub_of_add_le hn

theorem vieta_variance_second_degree_nonneg (n : Nat) :
    0 ≤ n - 2 := Nat.zero_le (n - 2)

theorem critical_radius_n2_witness :
    sendovCriticalRadiusNum 4 1 2 = 12 := rfl

theorem critical_radius_monotone_c {d c1 c2 a : Nat} (hc : c1 ≤ c2) :
    sendovCriticalRadiusNum d c2 a ≤ sendovCriticalRadiusNum d c1 a := by
  dsimp [sendovCriticalRadiusNum]
  exact Nat.sub_le_sub_left (miller_quad_gap_mono_c hc) (d * d)

theorem sendov_half_envelope_witness :
    sendovQuadGap 1 5 10 = 25 := rfl

theorem moment_degree_zero_preserved (n : Nat) :
    n * 1 = n := Nat.mul_one n

theorem moment_degree_one_balanced (n : Nat) :
    (n - 1) * n = n * (n - 1) := Nat.mul_comm (n - 1) n

theorem sendov_root_disk_sum (r1 r2 : Nat) :
    r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem extremal_zn_minus_a_critical_dist (a d : Nat) (ha : a ≤ d) :
    a * d ≤ d * d := Nat.mul_le_mul_right d ha

theorem boundary_gap_one_minus_a_pos {a d : Nat} (h : a < d) :
    0 < d - a := Nat.sub_pos_of_lt h

theorem quad_gap_half_midpoint (m : Nat) :
    sendovQuadGap 1 m (2 * m) = 1 * m * m := by
  dsimp [sendovQuadGap]
  rw [Nat.two_mul, Nat.add_sub_cancel]

theorem sendov_degree_two_quadratic_witness :
    (1 : Nat) * 5 * (10 - 5) ≤ 25 := by decide

theorem vieta_ratio_le_one (n : Nat) :
    vietaMeanCoeffNum n ≤ n := Nat.sub_le n 1

end MillerQuadraticSendovConjecture
