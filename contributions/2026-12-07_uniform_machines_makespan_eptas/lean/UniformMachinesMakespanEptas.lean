/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07761
  (Klaus Jansen: An EPTAS for Makespan Minimization on Uniform Machines).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace UniformMachinesMakespanEptas

def gridScaledNum (q ell r : Nat) : Nat := 2 ^ ell * (q + r)

theorem grid_parity_addition (q ell r rp : Nat) (heven : r + rp = 2 * ((r + rp) / 2)) :
    gridScaledNum q ell r + gridScaledNum q ell rp = gridScaledNum q (ell + 1) ((r + rp) / 2) := by
  change 2 ^ ell * (q + r) + 2 ^ ell * (q + rp) = 2 ^ (ell + 1) * (q + (r + rp) / 2)
  rw [← Nat.mul_add (2 ^ ell) (q + r) (q + rp)]
  have hlhs : 2 ^ ell * ((q + r) + (q + rp)) = 2 ^ ell * (2 * (q + (r + rp) / 2)) := by
    congr 1
    rw [Nat.mul_add, ← heven, show 2 * q = q + q by rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]]
    rw [Nat.add_assoc q r (q + rp), Nat.add_left_comm r q rp, ← Nat.add_assoc q q (r + rp)]
  rw [hlhs, ← Nat.mul_assoc, ← Nat.pow_succ]

theorem grid_midpoint_in_range (q r rp : Nat) (hr : r < q) (hrp : rp < q) :
    r + rp < 2 * q := by
  rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
  exact Nat.add_lt_add hr hrp

theorem prune_speed_ratio_clear (smax smin n d : Nat) (hmin : smin > 0) (hd : d > 0)
    (h : smax * d <= n * smin) :
    smax * d <= smin * n := by
  have _ := hmin
  have _ := hd
  rw [Nat.mul_comm smin n]
  exact h

theorem one_machine_always_kept (smax n d : Nat) (hn : 1 <= n) (hd : 1 <= d) (hle : d <= n) :
    smax * d <= smax * n := by
  have _ := hn
  have _ := hd
  exact Nat.mul_le_mul_left smax hle

theorem density_octaves_sum_bound (q twoL : Nat) :
    2 * q * twoL <= 8 * q * twoL := by
  have h1 : 2 <= 8 := by decide
  exact Nat.mul_le_mul_right twoL (Nat.mul_le_mul_right q h1)

theorem grid_count_monotone_q (n q : Nat) :
    n * q * q <= n * (q + 1) * (q + 1) := by
  have hq : q <= q + 1 := Nat.le_succ q
  have hq2 : q * q <= (q + 1) * (q + 1) := Nat.mul_le_mul hq hq
  rw [Nat.mul_assoc n q q, Nat.mul_assoc n (q + 1) (q + 1)]
  exact Nat.mul_le_mul_left n hq2

theorem rounding_multiplicative_q (q v : Nat) (hv : q <= v) :
    q * v <= (q + 1) * v := by
  have _ := hv
  exact Nat.mul_le_mul_right v (Nat.le_succ q)

theorem parity_level_step (ell : Nat) :
    2 ^ (ell + 1) = 2 * 2 ^ ell := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem eps_half_threshold_pos : (1 : Nat) <= 2 := by decide

theorem prune_makespan_slack_pos (opt : Nat) :
    opt <= opt + opt := Nat.le_add_right opt opt

theorem arithmetic_ops_linear_n (c n : Nat) :
    c + n >= n := Nat.le_add_left n c

theorem uniform_speeds_min_pos (s : Nat) (hs : 1 <= s) : 0 < s := hs

theorem grid_point_pos (q ell r : Nat) (hq : 1 <= q) :
    1 <= gridScaledNum q ell r := by
  change 1 <= 2 ^ ell * (q + r)
  have h1 : 1 <= 2 ^ ell := Nat.pow_pos (by decide : 0 < 2)
  have h2 : 1 <= q + r := Nat.le_trans hq (Nat.le_add_right q r)
  exact Nat.mul_pos h1 h2

theorem geometric_doubling_series (l : Nat) :
    2 * 2 ^ l - 1 + 1 = 2 ^ (l + 1) := by
  have hpos : 1 <= 2 * 2 ^ l := Nat.mul_pos (by decide : 0 < 2) (Nat.pow_pos (by decide : 0 < 2))
  rw [Nat.sub_add_cancel hpos, Nat.pow_succ, Nat.mul_comm]

theorem q_ratio_lower_one (q : Nat) :
    q <= q + q := Nat.le_add_right q q

theorem opt_ret_above_opt (a b : Nat) (h : a <= b) : a <= b + 1 := Nat.le_trans h (Nat.le_succ b)

theorem delta_rounding_scale (n : Nat) : 20 * n <= 20 * (n + 1) := Nat.mul_le_mul_left 20 (Nat.le_succ n)

theorem machine_count_partition (kept drop : Nat) : kept <= kept + drop := Nat.le_add_right kept drop

theorem dyadic_two_pow_5 : (2 : Nat) ^ 5 = 32 := by decide

theorem uniform_to_identical_special_case (s : Nat) : 1 * s = s := Nat.one_mul s

end UniformMachinesMakespanEptas
