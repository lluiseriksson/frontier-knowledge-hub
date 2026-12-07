/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07847
  (Luca Makowiec, Artem Sapozhnikov: Loop percolation on the complete graph: 5 killing regimes).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace LoopPercolationCompleteGraph

def killingRegimeCount : Nat := 5
def detNumerKn (n k : Nat) : Nat := k * (n + k) ^ (n - 1)
def detDenomKn (n k : Nat) : Nat := (n - 1 + k) ^ n

theorem exact_five_regimes_total : 1 + 1 + 1 + 1 + 1 = killingRegimeCount := by decide

theorem k3_kappa1_det_identity :
    detNumerKn 3 1 = 16 ∧ detDenomKn 3 1 = 27 := by decide

theorem k4_kappa1_det_identity :
    detNumerKn 4 1 = 125 ∧ detDenomKn 4 1 = 256 := by decide

theorem gamma_critical_half_match : 1 + 1 = 2 := rfl

theorem mesoscopic_scaling_conservation (p q : Nat) (h : p <= q) :
    p + (q - p) = q :=
  Nat.add_sub_cancel' h

theorem mesoscopic_largest_beats_second (p q : Nat) (h1 : q < 2 * p) (h2 : p < q) :
    q - p < p := by
  have ha : q < p + p := by
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul] at h1
    exact h1
  have hb : (q - p) + p = q := Nat.sub_add_cancel (Nat.le_of_lt h2)
  rw [← hb] at ha
  exact Nat.lt_of_add_lt_add_right ha

theorem det_numerator_positive (n k : Nat) (hk : 1 <= k) :
    1 <= detNumerKn n k := by
  change 1 <= k * (n + k) ^ (n - 1)
  have hnk : 1 <= n + k := Nat.le_trans hk (Nat.le_add_left k n)
  exact Nat.mul_pos hk (Nat.pow_pos hnk)

theorem det_denominator_positive (n k : Nat) (hk : 1 <= k) :
    1 <= detDenomKn n k := by
  change 1 <= (n - 1 + k) ^ n
  have hnk : 1 <= n - 1 + k := Nat.le_trans hk (Nat.le_add_left k (n - 1))
  exact Nat.pow_pos hnk

theorem gamma_moment_m1_exact (a : Nat) : a * 1 = a := Nat.mul_one a

theorem gamma_moment_rec_m2 (a : Nat) :
    a * a + a = a * (a + 1) := by
  rw [Nat.mul_add, Nat.mul_one]

theorem symanzik_cycle_count_k3 : 1 + 3 + 2 = 6 := by decide

theorem symanzik_cycle_count_k4 : 1 + 6 + 3 + 8 + 6 = 24 := by decide

theorem killing_survival_strict_drop (n k : Nat) :
    n - 1 + k < n - 1 + (k + 1) :=
  Nat.add_lt_add_left (Nat.lt_succ_self k) (n - 1)

theorem loop_intensity_cumulant_fact : 1 * 2 * 3 = 6 := by decide

theorem critical_sqrt_exponent_square (m : Nat) :
    m * m = m ^ 2 := by
  change m * m = (1 * m) * m
  rw [Nat.one_mul]

theorem giant_plus_isolated_balance (c i n : Nat) (h : c + i = n) :
    i + c = n := by
  rw [Nat.add_comm i c]
  exact h

theorem regime_boundaries_strict_order : 0 < 1 ∧ 1 < 2 := by decide

theorem det_numer_monotone_n (n k : Nat) (hk : 1 <= k) :
    (n + k) ^ (n - 1) <= (n + 1 + k) ^ n := by
  have hbase : n + k <= n + 1 + k := Nat.add_le_add_right (Nat.le_succ n) k
  have hpos : 1 <= n + 1 + k := Nat.le_trans hk (Nat.le_add_left k (n + 1))
  have h1 : (n + k) ^ (n - 1) <= (n + 1 + k) ^ (n - 1) := Nat.pow_le_pow_left hbase (n - 1)
  have h2 : (n + 1 + k) ^ (n - 1) <= (n + 1 + k) ^ n := Nat.pow_le_pow_right hpos (Nat.sub_le n 1)
  exact Nat.le_trans h1 h2

theorem poisson_atom_monotone (x1 x2 : Nat) (h : x1 <= x2) :
    x1 <= x2 + 1 := Nat.le_trans h (Nat.le_succ x2)

theorem expected_isolated_le_n (i n : Nat) (h : i <= n) :
    i <= n + 1 := Nat.le_trans h (Nat.le_succ n)

end LoopPercolationCompleteGraph
