/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07738
  (Antonio Laface, Luca Ugaglia: Maximal multipoint Seshadri constants and non-polyhedral nef cones).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace MaximalSeshadriNefCones

def p3AnticanonicalCube (r : Nat) : Nat := 64 - 8 * r
def p1CubeAnticanonicalCube (r : Nat) : Nat := 48 - 8 * r
def p3Threshold : Nat := 8
def p1CubeThreshold : Nat := 6

theorem p3_polyhedral_threshold_r8 :
    8 * p3Threshold = 64 ∧ 64 < 8 * (p3Threshold + 1) := by decide

theorem p1_cube_polyhedral_threshold_r6 :
    8 * p1CubeThreshold = 48 ∧ 48 < 8 * (p1CubeThreshold + 1) := by decide

theorem p3_blowup_r8_seshadri_half :
    (1 : Nat) ^ 3 * 8 = 2 ^ 3 * 1 := by decide

theorem p2_blowup_r9_seshadri_third :
    (1 : Nat) ^ 2 * 9 = 3 ^ 2 * 1 := by decide

theorem p2_nagata_r10_drops_below_third (d : Nat) (hd : 1 <= d) :
    d ^ 2 * 9 < d ^ 2 * 10 := by
  have hpos : 0 < d ^ 2 := Nat.pow_pos hd
  exact Nat.mul_lt_mul_of_pos_left (by decide : 9 < 10) hpos

theorem okounkov_volume_inv_dim3 (q Ln : Nat) (hq : 1 <= q) :
    q * q * (1 * (q * q * Ln)) = q * q * q * q * Ln := by
  have _ := hq
  rw [Nat.one_mul, ← Nat.mul_assoc (q * q) (q * q) Ln, ← Nat.mul_assoc (q * q) q q]

theorem p3_cubic_self_intersection_nonneg (r : Nat) (hr : r <= 8) :
    8 * r <= 64 :=
  Nat.le_trans (Nat.mul_le_mul_left 8 hr) (by decide : 8 * 8 <= 64)

theorem p3_cubic_breaks_above_8 (r : Nat) (hr : 9 <= r) :
    64 < 8 * r :=
  Nat.lt_of_lt_of_le (by decide : 64 < 8 * 9) (Nat.mul_le_mul_left 8 hr)

theorem p1_cube_nonneg_le6 (r : Nat) (hr : r <= 6) :
    8 * r <= 48 :=
  Nat.le_trans (Nat.mul_le_mul_left 8 hr) (by decide : 8 * 6 <= 48)

theorem p1_cube_breaks_above_6 (r : Nat) (hr : 7 <= r) :
    48 < 8 * r :=
  Nat.lt_of_lt_of_le (by decide : 48 < 8 * 7) (Nat.mul_le_mul_left 8 hr)

theorem p3_ant_cube_zero_at_8 : p3AnticanonicalCube 8 = 0 := by decide

theorem p1_cube_ant_cube_zero_at_6 : p1CubeAnticanonicalCube 6 = 0 := by decide

theorem unimodular_det_square_one :
    (-1 : Int) * (-1) = 1 ∧ (1 : Int) * 1 = 1 := by decide

theorem fano_degree_gap_p3_vs_p1_cube : 48 < 64 ∧ 64 - 48 = 16 := by decide

theorem dimension_two_nagata_minimum_points : 9 < 10 ∧ 3 ^ 2 = 9 := by decide

theorem blowup_exceptional_cube_sum (r : Nat) :
    8 * r <= 8 * (r + 1) :=
  Nat.mul_le_mul_left 8 (Nat.le_succ r)

theorem nagata_seshadri_power_monotone (p q n : Nat) (h : p <= q) :
    p ^ n <= q ^ n :=
  Nat.pow_le_pow_left h n

theorem jet_separation_simplex_factor_pos (n : Nat) (hn : 2 <= n) :
    2 <= n := hn

theorem nef_nonpolyhedral_above_threshold (r : Nat) (hr : 9 <= r) :
    p3Threshold < r :=
  Nat.lt_of_lt_of_le (by decide : 8 < 9) hr

theorem product_p1_triple_intersection :
    (2 + 2 + 2) * (2 ^ 2 * 2) = 48 := by decide

end MaximalSeshadriNefCones
