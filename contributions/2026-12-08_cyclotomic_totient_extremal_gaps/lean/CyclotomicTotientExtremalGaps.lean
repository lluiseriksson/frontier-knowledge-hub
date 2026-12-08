namespace CyclotomicTotientExtremalGaps

def cycloPhiDeg (d p : Nat) : Nat := d * (p - 1)

def maxGapCount (p m : Nat) : Nat := 2 * (p / m)

def radicalGapCount (p s : Nat) : Nat := 2 * (p / s)

def firstPairLeft (j m d : Nat) : Nat := j * m - d

def firstPairRight (j m : Nat) : Nat := j * m

def secondPairLeft (D j m : Nat) : Nat := D - j * m

def secondPairRight (D j m d : Nat) : Nat := D - j * m + d

def truncIndex (b p : Nat) : Nat := (b - 1) / p

def maxBlockZeroRunAllowed (d : Nat) : Nat := d - 1

theorem phi15_example_params :
    cycloPhiDeg 2 5 = 8 /\ maxGapCount 5 3 = 2 /\
    firstPairLeft 1 3 2 = 1 /\ firstPairRight 1 3 = 3 := by decide

theorem phi255_example_params :
    cycloPhiDeg 8 17 = 128 /\ maxGapCount 17 15 = 2 /\
    firstPairLeft 1 15 8 = 7 /\ secondPairLeft 128 1 15 = 113 := by decide

theorem phi45_radical_params :
    radicalGapCount 5 3 = 2 /\ 3 * 2 = 6 /\
    cycloPhiDeg 6 5 = 24 := by decide

theorem first_pair_span (j m d : Nat) (h : d <= j * m) :
    firstPairRight j m - firstPairLeft j m d = d := by
  unfold firstPairRight firstPairLeft
  exact Nat.sub_sub_self h

theorem second_pair_span (D j m d : Nat) :
    secondPairRight D j m d - secondPairLeft D j m = d := by
  unfold secondPairRight secondPairLeft
  exact Nat.add_sub_cancel_left (D - j * m) d

theorem extremal_gap_count_even (p m : Nat) :
    maxGapCount p m % 2 = 0 := by
  unfold maxGapCount
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left (p / m) 2

theorem extremal_gap_positive_when_p_gt_m (p m : Nat) (h1 : 0 < m) (h2 : m <= p) :
    2 <= maxGapCount p m := by
  unfold maxGapCount
  have hq : 1 <= p / m := Nat.div_pos h2 h1
  exact Nat.mul_le_mul_left 2 hq

theorem count_zero_when_p_lt_m (p m : Nat) (h : p < m) :
    maxGapCount p m = 0 := by
  unfold maxGapCount
  rw [Nat.div_eq_of_lt h, Nat.mul_zero]

theorem trunc_bound_below_deg (b d p : Nat) (hb : 1 <= b) (hd : b <= d * p) :
    truncIndex b p < d := by
  unfold truncIndex
  have h1 : b - 1 < b := Nat.sub_lt hb (by decide : 0 < 1)
  have hsub : b - 1 < d * p := Nat.lt_of_lt_of_le h1 hd
  cases Nat.lt_or_ge ((b - 1) / p) d with
  | inl hlt => exact hlt
  | inr hge =>
    have hm : d * p <= ((b - 1) / p) * p := Nat.mul_le_mul_right p hge
    have hdm : ((b - 1) / p) * p <= b - 1 := Nat.div_mul_le_self (b - 1) p
    have hcontra : d * p < d * p := Nat.lt_of_le_of_lt (Nat.le_trans hm hdm) hsub
    exact absurd hcontra (Nat.lt_irrefl _)

theorem product_degree_split (d p : Nat) (hp : 1 <= p) :
    cycloPhiDeg d p + d = d * p := by
  unfold cycloPhiDeg
  have h1 : d * (p - 1) + d * 1 = d * (p - 1 + 1) := (Nat.mul_add d (p - 1) 1).symm
  rw [Nat.mul_one] at h1
  rw [Nat.sub_add_cancel hp] at h1
  exact h1

theorem second_pair_bounds_deg (D j m d : Nat) (hjm : d <= j * m) (hle : j * m <= D) :
    secondPairRight D j m d <= D := by
  unfold secondPairRight
  have h1 : D - j * m + j * m = D := Nat.sub_add_cancel hle
  have h2 : D - j * m + d <= D - j * m + j * m := Nat.add_le_add_left hjm (D - j * m)
  rw [h1] at h2
  exact h2

theorem prefix_index_mirror_sum (d i : Nat) (_hi : 1 <= i) (hle : i <= d - 2) :
    i + (d - 1 - i) = d - 1 := by
  have h1 : i <= d - 1 := Nat.le_trans hle (Nat.sub_le_sub_left (by decide : 1 <= 2) d)
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel h1

theorem min_index_half_bound (i k d : Nat) (hsum : i + k = d - 1) (hik : i <= k) :
    2 * i <= d - 1 := by
  have h1 : i + i <= i + k := Nat.add_le_add_left hik i
  rw [hsum] at h1
  rw [Nat.two_mul]
  exact h1

theorem radical_divisor_scale (h phis : Nat) :
    h * phis + 0 = h * phis := Nat.add_zero _

theorem block_zero_run_strictly_lt_d (d : Nat) (hd : 1 <= d) :
    maxBlockZeroRunAllowed d < d := by
  unfold maxBlockZeroRunAllowed
  exact Nat.sub_lt hd (by decide : 0 < 1)

theorem phi_mp_endpoints_disjoint (j m _d D : Nat) (hjm : j * m < D - j * m) :
    firstPairRight j m < secondPairLeft D j m := hjm

theorem even_block_range_disjoint (h d : Nat) (hd : 2 * h <= d) :
    h <= d - h := Nat.le_sub_of_add_le (by rw [← Nat.two_mul]; exact hd)

theorem phi2_binary_no_gap :
    cycloPhiDeg 1 2 = 1 /\ maxBlockZeroRunAllowed 1 = 0 := by decide

theorem count_monotone_in_p (p1 p2 m : Nat) (h : p1 <= p2) :
    maxGapCount p1 m <= maxGapCount p2 m := by
  unfold maxGapCount
  exact Nat.mul_le_mul_left 2 (Nat.div_le_div_right h)

theorem deg_monotone_in_p (d p1 p2 : Nat) (h : p1 <= p2) :
    cycloPhiDeg d p1 <= cycloPhiDeg d p2 := by
  unfold cycloPhiDeg
  exact Nat.mul_le_mul_left d (Nat.sub_le_sub_right h 1)

#print axioms phi15_example_params
#print axioms first_pair_span
#print axioms second_pair_span
#print axioms extremal_gap_count_even
#print axioms count_zero_when_p_lt_m
#print axioms trunc_bound_below_deg
#print axioms product_degree_split
#print axioms second_pair_bounds_deg
#print axioms block_zero_run_strictly_lt_d
#print axioms count_monotone_in_p

end CyclotomicTotientExtremalGaps
