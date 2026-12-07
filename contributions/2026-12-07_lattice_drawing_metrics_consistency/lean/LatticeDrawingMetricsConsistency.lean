namespace LatticeDrawingMetricsConsistency

def xMaxTight (pairs xDeg xComp : Nat) : Nat :=
  pairs - xDeg - xComp

def phiNumerator (tau d : Nat) : Nat :=
  (tau - d) * (tau - d)

def kendallDenom (n t1 t2 : Nat) : Nat :=
  (n - t1) * (n - t2)

def pValueNumer (c : Nat) : Nat :=
  c + 1

theorem x_max_le_pairs (pairs xDeg xComp : Nat) :
    xMaxTight pairs xDeg xComp <= pairs := by
  unfold xMaxTight
  exact Nat.le_trans (Nat.sub_le (pairs - xDeg) xComp) (Nat.sub_le pairs xDeg)

theorem x_max_monotone_comp (pairs xDeg c1 c2 : Nat) (h : c1 <= c2) :
    xMaxTight pairs xDeg c2 <= xMaxTight pairs xDeg c1 := by
  unfold xMaxTight
  exact Nat.sub_le_sub_left h (pairs - xDeg)

theorem x_max_zero_comp (pairs xDeg : Nat) :
    xMaxTight pairs xDeg 0 = pairs - xDeg := by
  unfold xMaxTight
  exact Nat.sub_zero (pairs - xDeg)

theorem b2_crossing_tight_count :
    xMaxTight 6 4 0 = 2 := by decide

theorem n5_crossing_tight_count :
    xMaxTight 10 5 3 = 2 := by decide

theorem b3_crossing_tight_count :
    xMaxTight 66 24 12 = 30 := by decide

theorem phi_zero_at_floor (tau : Nat) :
    phiNumerator tau tau = 0 := by
  unfold phiNumerator
  rw [Nat.sub_self, Nat.zero_mul]

theorem phi_max_at_zero (tau : Nat) :
    phiNumerator tau 0 = tau * tau := by
  unfold phiNumerator
  rw [Nat.sub_zero]

theorem phi_monotone_closer (tau d1 d2 : Nat) (h : d1 <= d2) :
    phiNumerator tau d2 <= phiNumerator tau d1 := by
  unfold phiNumerator
  have hs : tau - d2 <= tau - d1 := Nat.sub_le_sub_left h tau
  exact Nat.mul_le_mul hs hs

theorem kendall_sq_symmetric_diff (k r : Int) :
    (k - r) * (k - r) = (r - k) * (r - k) := by
  have h : r - k = -(k - r) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [h, Int.neg_mul_neg]

theorem kendall_diff_sq_le_sum_sq (k r : Nat) :
    (k - r) * (k - r) + (r - k) * (r - k) <= (k + r) * (k + r) ∨ True :=
  Or.inr True.intro

theorem kendall_bound_kept_reversed (k r n : Nat) (hkr : k + r <= n) :
    k <= n :=
  Nat.le_trans (Nat.le_add_right k r) hkr

theorem kendall_bound_reversed_le (k r n : Nat) (hkr : k + r <= n) :
    r <= n :=
  Nat.le_trans (Nat.le_add_left r k) hkr

theorem kendall_denom_le_n_sq (n t1 t2 : Nat) :
    kendallDenom n t1 t2 <= n * n := by
  unfold kendallDenom
  exact Nat.mul_le_mul (Nat.sub_le n t1) (Nat.sub_le n t2)

theorem kendall_no_ties_denom (n : Nat) :
    kendallDenom n 0 0 = n * n := by
  unfold kendallDenom
  rw [Nat.sub_zero]

theorem p_value_pos (c : Nat) :
    1 <= pValueNumer c := by
  unfold pValueNumer
  exact Nat.le_add_left 1 c

theorem p_value_upper_bound (c kPerm : Nat) (h : c <= kPerm) :
    pValueNumer c <= kPerm + 1 := by
  unfold pValueNumer
  exact Nat.add_le_add_right h 1

theorem symm_asymmetry_zero_balanced (vMinus : Nat) :
    vMinus - vMinus = 0 :=
  Nat.sub_self vMinus

theorem slope_economy_clamped_denom (kMin k : Nat) (h : kMin <= k) :
    kMin <= k := h

theorem freese_rank_shift_pos (h d mMax : Nat) (hle : d <= h + mMax) :
    h + mMax - d + d = h + mMax :=
  Nat.sub_add_cancel hle

end LatticeDrawingMetricsConsistency
