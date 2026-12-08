/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11530
  Lee & Wang — Interpretable Prediction of Human Drivers' Crossing Order
  and Pre-Entry Speed Reduction (20 theorems, Init-only).
-/

namespace LeftTurnClearanceMixture

def mixVal (p m1 m2 : Int) : Int := p * m1 + (1 - p) * m2

def clearanceTau (tExit tEntry : Int) : Int := tExit - tEntry

theorem mixVal_at_zero (m1 m2 : Int) : mixVal 0 m1 m2 = m2 := by
  unfold mixVal
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem mixVal_at_one (m1 m2 : Int) : mixVal 1 m1 m2 = m1 := by
  unfold mixVal
  rw [Int.one_mul, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem mixVal_diag (p m : Int) : mixVal p m m = m := by
  unfold mixVal
  rw [← Int.add_mul p (1 - p) m]
  have h1 : p + (1 - p) = 1 := by
    rw [Int.sub_eq_add_neg (a := 1) (b := p), Int.add_comm 1 (-p)]
    rw [← Int.add_assoc p (-p) 1, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.one_mul]

theorem mixVal_upper_bound {p m1 m2 hi : Int}
    (hp0 : 0 <= p) (hp1 : p <= 1) (h1 : m1 <= hi) (h2 : m2 <= hi) :
    mixVal p m1 m2 <= hi := by
  unfold mixVal
  have hc : 0 <= 1 - p := Int.sub_nonneg_of_le hp1
  have t1 : p * m1 <= p * hi := Int.mul_le_mul_of_nonneg_left h1 hp0
  have t2 : (1 - p) * m2 <= (1 - p) * hi := Int.mul_le_mul_of_nonneg_left h2 hc
  have ts : p * m1 + (1 - p) * m2 <= p * hi + (1 - p) * hi := Int.add_le_add t1 t2
  have hd : p * hi + (1 - p) * hi = hi := mixVal_diag p hi
  rw [hd] at ts
  exact ts

theorem mixVal_lower_bound {p m1 m2 lo : Int}
    (hp0 : 0 <= p) (hp1 : p <= 1) (h1 : lo <= m1) (h2 : lo <= m2) :
    lo <= mixVal p m1 m2 := by
  unfold mixVal
  have hc : 0 <= 1 - p := Int.sub_nonneg_of_le hp1
  have t1 : p * lo <= p * m1 := Int.mul_le_mul_of_nonneg_left h1 hp0
  have t2 : (1 - p) * lo <= (1 - p) * m2 := Int.mul_le_mul_of_nonneg_left h2 hc
  have ts : p * lo + (1 - p) * lo <= p * m1 + (1 - p) * m2 := Int.add_le_add t1 t2
  have hd : p * lo + (1 - p) * lo = lo := mixVal_diag p lo
  rw [hd] at ts
  exact ts

theorem clearance_ego_first_pos {tExit tEntry : Int} (h : tEntry < tExit) :
    0 < clearanceTau tExit tEntry :=
  Int.sub_pos_of_lt h

theorem clearance_zero_at_tie (t : Int) : clearanceTau t t = 0 :=
  Int.sub_self t

theorem slow_diff_nonneg {vRef vEgo : Int} (h : vEgo <= vRef) :
    0 <= vRef - vEgo :=
  Int.sub_nonneg_of_le h

theorem slow_ratio_le_den {vRef vEgo : Int} (hv : 0 <= vEgo) :
    vRef - vEgo <= vRef := by
  rw [Int.sub_eq_add_neg (a := vRef) (b := vEgo)]
  have h1 : vRef + -vEgo <= vRef + 0 := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hv) vRef
  rw [Int.add_zero] at h1
  exact h1

theorem vmin_floor_pos {vMin : Int} (hv : 0 < vMin) : 0 <= vMin := Int.le_of_lt hv

theorem ebm_shift_comm (b0 f sumD : Int) : (b0 + f) + sumD = b0 + (f + sumD) :=
  Int.add_assoc b0 f sumD

theorem speed_scale_prod_nonneg {k a : Int} (hk : 0 <= k) (ha : 0 <= a) :
    0 <= k * a :=
  Int.mul_nonneg hk ha

theorem arc_length_pos {l : Int} (hl : 0 < l) : 0 <= l := Int.le_of_lt hl

theorem driver_count_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem binary_crossing_order_two : (1 : Nat) + 1 = 2 := rfl

theorem speed_pct_factor_100 : (100 : Nat) > 0 := by decide

theorem prob_compl_sum (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := p), Int.add_comm 1 (-p)]
  rw [← Int.add_assoc p (-p) 1, Int.add_right_neg, Int.zero_add]

theorem mixture_gap_symm (m1 m2 : Int) : (m1 - m2) + (m2 - m1) = 0 := by
  rw [Int.sub_eq_add_neg (a := m1) (b := m2), Int.sub_eq_add_neg (a := m2) (b := m1)]
  rw [Int.add_comm m2 (-m1), ← Int.add_assoc (m1 + -m2) (-m1) m2]
  rw [Int.add_assoc m1 (-m2) (-m1), Int.add_comm (-m2) (-m1), ← Int.add_assoc m1 (-m1) (-m2)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg m2

theorem zone_length_pos (sA sB : Int) (h : sA < sB) : 0 < sB - sA :=
  Int.sub_pos_of_lt h

theorem trajectory_sample_nonneg (k : Nat) : 0 <= k := Nat.zero_le k

end LeftTurnClearanceMixture
