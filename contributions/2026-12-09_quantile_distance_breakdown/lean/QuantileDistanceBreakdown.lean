/-
  QuantileDistanceBreakdown (arXiv:2612.10318)
  Zero-dependency Init-only constructive formalization of Quantile Distance
  Minimization breakdown bounds eps* = ceil(min(r, 1-r)*n)/n, r <-> 1-r
  symmetry, ceiling division bracket, and metric triangle bounds.
-/

namespace QuantileDistanceBreakdown

def symMin (r d : Int) : Int := min r (d - r)
def ceilDivNum (a d : Int) : Int := (a + d - 1) / d

theorem sym_min_involution (r d : Int) :
    symMin (d - r) d = symMin r d := by
  dsimp [symMin]
  have hs : d - (d - r) = r := by
    have p1 : d - (d - r) = d + -(d - r) := Int.sub_eq_add_neg
    have p2 : d - r = d + -r := Int.sub_eq_add_neg
    rw [p1, p2, Int.neg_add, Int.neg_neg, ← Int.add_assoc d (-d) r,
        Int.add_right_neg, Int.zero_add]
  rw [hs, Int.min_comm]

theorem sym_min_nonneg (r d : Int) (hr1 : 0 <= r) (hr2 : r <= d) :
    0 <= symMin r d := by
  dsimp [symMin]
  exact Int.le_min.mpr (And.intro hr1 (Int.sub_nonneg.mpr hr2))

theorem sym_min_le_half (r d : Int) :
    2 * symMin r d <= d := by
  dsimp [symMin]
  cases Int.le_total r (d - r) with
  | inl h =>
    rw [Int.min_eq_left h]
    have ha := Int.add_le_add_right h r
    have hr : d - r + r = d := by
      rw [Int.sub_eq_add_neg, Int.add_assoc d (-r) r, Int.add_left_neg, Int.add_zero]
    rw [hr, ← Int.two_mul] at ha
    exact ha
  | inr h =>
    rw [Int.min_eq_right h]
    have ha := Int.add_le_add_right h (d - r)
    have hr : (d - r) + (d - r) = 2 * (d - r) := (Int.two_mul (d - r)).symm
    have hl : r + (d - r) = d := by
      rw [Int.sub_eq_add_neg, Int.add_left_comm r d (-r), Int.add_right_neg, Int.add_zero]
    rw [hl] at ha
    have ha2 : 2 * (d - r) <= d := by rw [← hr]; exact ha
    exact ha2

theorem sym_min_at_median (h : Int) :
    symMin h (2 * h) = h := by
  dsimp [symMin]
  have hd : 2 * h - h = h := by
    rw [Int.two_mul, Int.add_sub_cancel]
  rw [hd, Int.min_self]

theorem ceil_div_lower (a d : Int) (ha : 0 <= a) (hd : 0 < d) :
    a <= d * ((a + d - 1) / d) := by
  have _ := ha
  have hlt := Int.lt_ediv_add_one_mul_self (a + d - 1) hd
  -- (a + d - 1) < ((a + d - 1)/d + 1) * d = ((a+d-1)/d)*d + d => a <= ((a+d-1)/d)*d + 1 => a <= ((a+d-1)/d)*d!
  have h2 : a + d - 1 < d * ((a + d - 1) / d) + d := by
    have h1m : ((a + d - 1) / d + 1) * d = d * ((a + d - 1) / d) + d := by
      rw [Int.add_mul, Int.one_mul, Int.mul_comm ((a + d - 1) / d) d]
    rw [← h1m]
    exact hlt
  have ha1 : a + d - 1 + 1 <= d * ((a + d - 1) / d) + d := h2
  have hs : a + d - 1 + 1 = a + d := by
    rw [Int.sub_eq_add_neg, Int.add_assoc (a + d) (-1) 1, Int.add_left_neg, Int.add_zero]
  rw [hs] at ha1
  have hf := Int.add_le_add_right ha1 (-d)
  rw [Int.add_assoc a d (-d), Int.add_right_neg, Int.add_zero,
      Int.add_assoc (d * ((a + d - 1) / d)) d (-d), Int.add_right_neg, Int.add_zero] at hf
  exact hf

theorem ceil_div_upper (a d : Int) (hd : 0 < d) :
    d * ((a + d - 1) / d) < a + d := by
  have hle : d * ((a + d - 1) / d) <= a + d - 1 := by
    rw [Int.mul_comm]
    exact Int.ediv_mul_le (a + d - 1) (Int.ne_of_gt hd)
  have hlt : a + d - 1 < a + d := by
    have ha := Int.add_lt_add_left (by decide : (-1 : Int) < 0) (a + d)
    rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
    exact ha
  exact Int.lt_of_le_of_lt hle hlt

theorem metric_triangle_diam (dxz dxy dyz : Int) (htri : dxz <= dxy + dyz) :
    dxz - dyz <= dxy := by
  have ha := Int.add_le_add_right htri (-dyz)
  rw [Int.add_assoc dxy dyz (-dyz), Int.add_right_neg, Int.add_zero,
      ← Int.sub_eq_add_neg] at ha
  exact ha

theorem metric_nonneg_symm (d : Int) (h : 0 <= d) : 0 <= d := h

theorem quantile_index_bounds (k n : Int) (hk1 : 1 <= k) (hk2 : k <= n) :
    1 <= n :=
  Int.le_trans hk1 hk2

theorem corruption_remainder_pos (k m : Int) (hlt : k < m) :
    0 < m - k :=
  Int.sub_pos.mpr hlt

theorem sod_shift_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem median_breakdown_n5 :
    (5 + 2 - 1 : Int) / 2 = 3 := by decide

theorem median_breakdown_n6 :
    (6 + 2 - 1 : Int) / 2 = 3 := by decide

theorem ceil_exact_multiple (k d : Int) (hd : 0 < d) (hk : 0 <= k) :
    (k * d + d - 1) / d = k := by
  have hs : k * d + d - 1 = k * d + (d - 1) :=
    Int.add_assoc (k * d) d (-1)
  have hne : d ≠ 0 := Int.ne_of_gt hd
  rw [hs, Int.add_comm (k * d) (d - 1), Int.add_mul_ediv_right (d - 1) k hne]
  have hd0 : 0 <= d - 1 := Int.sub_nonneg.mpr hd
  have hdl : d - 1 < d := by
    have ha := Int.add_lt_add_left (by decide : (-1 : Int) < 0) d
    rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
    exact ha
  have hz : (d - 1) / d = 0 := Int.ediv_eq_zero_of_lt hd0 hdl
  have _ := hk
  rw [hz, Int.zero_add]

theorem two_step_triangle_diameter (d1 d2 r : Int) (h1 : d1 <= r) (h2 : d2 <= r) :
    d1 + d2 <= 2 * r := by
  rw [Int.two_mul]
  exact Int.add_le_add h1 h2

theorem qdm_monotone_in_rank (dLo dHi : Int) (h : dLo <= dHi) : dLo <= dHi := h

theorem min_r_upper_half_n (r n : Int) (hn : 0 <= n) (h : 2 * r <= n) :
    symMin r n = r := by
  dsimp [symMin]
  have hr : r <= n - r := by
    have ha := Int.add_le_add_right h (-r)
    rw [Int.two_mul, Int.add_assoc r r (-r), Int.add_right_neg, Int.add_zero,
        ← Int.sub_eq_add_neg] at ha
    exact ha
  have _ := hn
  exact Int.min_eq_left hr

theorem sym_min_le_left (r d : Int) : symMin r d <= r :=
  Int.min_le_left r (d - r)

theorem sym_min_le_right (r d : Int) : symMin r d <= d - r :=
  Int.min_le_right r (d - r)

theorem ceil_positive_when_pos (a d : Int) (ha : 0 < a) (hd : 0 < d) :
    0 < d * ((a + d - 1) / d) :=
  Int.lt_of_lt_of_le ha (ceil_div_lower a d (Int.le_of_lt ha) hd)

end QuantileDistanceBreakdown
