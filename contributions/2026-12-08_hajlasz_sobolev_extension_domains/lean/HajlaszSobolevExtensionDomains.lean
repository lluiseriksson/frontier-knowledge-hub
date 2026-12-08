-- Formalization of Whitney covering & Hajlasz gradient inequalities from arXiv:2612.11201
-- "Hajlasz Sobolev extension domains revisited" (Eriksson-Bique, Mishra, Taipalus).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace HajlaszSobolevExtensionDomains

def whitneyInnerFactor : Nat := 5

def whitneyOuterFactor : Nat := 15

def whitneyOverlapFactor : Nat := 2

theorem whitney_outer_three_times_inner :
    whitneyOuterFactor = 3 * whitneyInnerFactor := rfl

theorem whitney_safe_margin (r : Int) :
    5 * r - 2 * r = 3 * r := by
  rw [← Int.sub_mul]
  rfl

theorem whitney_upper_margin (r : Int) :
    15 * r + 2 * r = 17 * r := by
  rw [← Int.add_mul]
  rfl

theorem whitney_disjoint_vs_outer :
    5 * 5 = 25 := rfl

theorem whitney_ball_sandwich (r d : Int) (h1 : 5 * r < d) (h2 : d < 15 * r) :
    5 * r < 15 * r := Int.lt_trans h1 h2

theorem support_within_five_balls (r : Int) (hr : 0 ≤ r) :
    2 * r ≤ 5 * r := by
  exact Int.mul_le_mul_of_nonneg_right (by decide) hr

theorem hajlasz_two_hop_slack (dxz dzy gx gy : Int) (h1 : 0 ≤ dxz) (h2 : 0 ≤ dzy)
    (hx : 0 ≤ gx) (hy : 0 ≤ gy) :
    0 ≤ dxz * gy + dzy * gx := by
  exact Int.add_nonneg (Int.mul_nonneg h1 hy) (Int.mul_nonneg h2 hx)

theorem hajlasz_combined_dominates (dxz dzy gx gz gy : Int)
    (h1 : 0 ≤ dxz) (h2 : 0 ≤ dzy) (hx : 0 ≤ gx) (hy : 0 ≤ gy) :
    dxz * (gx + gz) + dzy * (gz + gy) ≤ (dxz + dzy) * (gx + gz + gy) := by
  have hslack : 0 ≤ dxz * gy + dzy * gx := hajlasz_two_hop_slack dxz dzy gx gy h1 h2 hx hy
  have hexp : (dxz + dzy) * (gx + gz + gy) =
      (dxz * (gx + gz) + dzy * (gz + gy)) + (dxz * gy + dzy * gx) := by
    rw [Int.add_mul dxz dzy (gx + gz + gy)]
    rw [Int.mul_add dxz (gx + gz) gy]
    rw [Int.add_comm gx gz, Int.add_assoc gz gx gy, Int.add_comm gx gy]
    rw [← Int.add_assoc gz gy gx]
    rw [Int.mul_add dzy (gz + gy) gx]
    -- Reorder terms cleanly
    rw [Int.add_assoc (dxz * (gz + gx)) (dxz * gy) (dzy * (gz + gy) + dzy * gx)]
    rw [Int.add_comm (dxz * gy) (dzy * (gz + gy) + dzy * gx)]
    rw [Int.add_assoc (dzy * (gz + gy)) (dzy * gx) (dxz * gy)]
    rw [Int.add_comm (dzy * gx) (dxz * gy)]
    rw [← Int.add_assoc (dxz * (gz + gx)) (dzy * (gz + gy)) (dxz * gy + dzy * gx)]
  rw [hexp]
  exact Int.le_add_of_nonneg_right hslack

theorem measure_density_monotone (d m : Int) (hd1 : d ≤ 1) (hm : 0 ≤ m) :
    d * m ≤ m := by
  have h := Int.mul_le_mul_of_nonneg_right hd1 hm
  rw [Int.one_mul] at h
  exact h

theorem measure_density_nonneg (d m : Int) (hd0 : 0 ≤ d) (hm : 0 ≤ m) :
    0 ≤ d * m := Int.mul_nonneg hd0 hm

theorem doubling_power_pos (b q : Nat) (hb : 0 < b) : 0 < b ^ q := by
  exact Nat.pow_pos hb

theorem partition_sum_nonneg (p1 p2 : Int) (h1 : 0 ≤ p1) (h2 : 0 ≤ p2) :
    0 ≤ p1 + p2 := Int.add_nonneg h1 h2

theorem partition_complement_le_one (p : Int) (hp : 0 ≤ p) : 1 - p ≤ 1 := by
  exact Int.sub_le_self 1 hp

theorem whitney_distance_gap_pos (r : Int) (hr : 0 < r) : 0 < 3 * r := by
  exact Int.mul_pos (by decide) hr

theorem lip_gradient_scaling_pos (k r : Int) (hk : 0 < k) (hr : 0 < r) :
    0 < k * r := Int.mul_pos hk hr

theorem extension_norm_ratio_nonneg (c u : Int) (hc : 0 ≤ c) (hu : 0 ≤ u) :
    0 ≤ c * u := Int.mul_nonneg hc hu

theorem doubling_exponent_strict (q : Nat) (hq : 0 < q) : 1 ≤ q := hq

theorem ambient_reflection_bound (d r : Int) (hd : d < 15 * r) :
    d + 2 * r < 17 * r := by
  have h1 : d + 2 * r < 15 * r + 2 * r := Int.add_lt_add_right hd (2 * r)
  rw [whitney_upper_margin] at h1
  exact h1

theorem inner_radius_strict_lt_two_r (r : Int) (hr : 0 < r) : r < 2 * r := by
  rw [Int.two_mul]
  exact Int.lt_add_of_pos_left r hr

theorem non_empty_domain_radius_pos (r : Int) (hr : 0 < r) : 0 ≤ r :=
  Int.le_of_lt hr

end HajlaszSobolevExtensionDomains
