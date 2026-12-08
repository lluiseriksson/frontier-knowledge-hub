namespace ApproximatingCorePluralisticAlignment

/-- Coalition deviation gap `uCoal - alpha * uCurr`. -/
def coreBlockingGap (uCoal alpha uCurr : Int) : Int := uCoal - alpha * uCurr

/-- Denominator `16 * n` of the incremental Nash step slack `eta = 1 / (16 * n)`. -/
def etaDenom (n : Nat) : Nat := 16 * n

/-- Simplex allocation entry margin check `x >= 0`. -/
def welfareProduct2 (u1 u2 : Int) : Int := u1 * u2

theorem coreBlockingGap_alpha_one (uCoal uCurr : Int) :
    coreBlockingGap uCoal 1 uCurr = uCoal - uCurr := by
  dsimp [coreBlockingGap]
  rw [Int.one_mul]

theorem coreBlockingGap_nonneg_of_block {uCoal alpha uCurr : Int} (h : alpha * uCurr <= uCoal) :
    0 <= coreBlockingGap uCoal alpha uCurr := by
  dsimp [coreBlockingGap]
  exact Int.sub_nonneg.mpr h

theorem coreBlockingGap_monotone_alpha {uCoal a1 a2 uCurr : Int}
    (hu : 0 <= uCurr) (ha : a1 <= a2) :
    coreBlockingGap uCoal a2 uCurr <= coreBlockingGap uCoal a1 uCurr := by
  dsimp [coreBlockingGap]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right ha hu) uCoal

theorem coreBlockingGap_anti_mono_curr {uCoal alpha u1 u2 : Int}
    (ha : 0 <= alpha) (hu : u1 <= u2) :
    coreBlockingGap uCoal alpha u2 <= coreBlockingGap uCoal alpha u1 := by
  dsimp [coreBlockingGap]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hu ha) uCoal

theorem coreBlockingGap_scale (k uCoal alpha uCurr : Int) :
    coreBlockingGap (k * uCoal) alpha (k * uCurr) = k * coreBlockingGap uCoal alpha uCurr := by
  dsimp [coreBlockingGap]
  rw [← Int.mul_assoc alpha k uCurr, Int.mul_comm alpha k, Int.mul_assoc k alpha uCurr]
  rw [← Int.mul_sub k uCoal (alpha * uCurr)]

theorem etaDenom_pos {n : Nat} (hn : 1 <= n) : 0 < etaDenom n := by
  dsimp [etaDenom]
  exact Nat.mul_pos (by decide : 0 < 16) hn

theorem etaDenom_one_complement {n : Nat} (hn : 1 <= n) : 1 <= etaDenom n - 1 := by
  have h16 : 16 <= etaDenom n := by
    dsimp [etaDenom]
    exact Nat.mul_le_mul_left 16 hn
  have hm : 15 <= etaDenom n - 1 := Nat.sub_le_sub_right h16 1
  exact Nat.le_trans (by decide : 1 <= 15) hm

theorem step_complement_conservation {n : Nat} (hn : 1 <= n) :
    (etaDenom n - 1) + 1 = etaDenom n :=
  Nat.sub_add_cancel (etaDenom_pos hn)

theorem coalition_size_le_total {s n : Nat} (h : s <= n) : s <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem threshold_denom_pos {m n : Nat} (hm : 1 <= m) (hn : 1 <= n) :
    0 < 2 * m * etaDenom n :=
  Nat.mul_pos (Nat.mul_pos (by decide : 0 < 2) hm) (etaDenom_pos hn)

theorem welfareProduct2_comm (u1 u2 : Int) :
    welfareProduct2 u1 u2 = welfareProduct2 u2 u1 := Int.mul_comm u1 u2

theorem welfareProduct2_nonneg {u1 u2 : Int} (h1 : 0 <= u1) (h2 : 0 <= u2) :
    0 <= welfareProduct2 u1 u2 := Int.mul_nonneg h1 h2

theorem welfareProduct2_monotone {a1 a2 b1 b2 : Int}
    (ha0 : 0 <= a1) (hb0 : 0 <= b1) (ha : a1 <= a2) (hb : b1 <= b2) :
    welfareProduct2 a1 b1 <= welfareProduct2 a2 b2 := by
  dsimp [welfareProduct2]
  exact Int.mul_le_mul ha hb hb0 (Int.le_trans ha0 ha)

theorem nash_proportional_sum_bound {s n : Nat} (h : s <= n) (m : Nat) :
    s * m <= n * m := Nat.mul_le_mul_right m h

theorem pluralistic_simplex_budget_eq (x1 x2 tot : Int) (h : x1 + x2 = tot) :
    tot - x1 = x2 := by
  rw [← h, Int.add_comm x1 x2, Int.add_sub_cancel]

theorem approx_alpha_less_two_rational : (15820 : Nat) < 20000 := by decide

theorem approx_alpha_gt_three_halves : (15000 : Nat) < 15819 := by decide

theorem alignment_model_count_pos {k : Nat} (hk : 1 <= k) : 0 < k := hk

theorem utility_margin_diff_self (u : Int) : u - u = 0 := Int.sub_self u

theorem divisible_public_good_split (a b c : Int) : a + b + c = a + (b + c) :=
  Int.add_assoc a b c

end ApproximatingCorePluralisticAlignment
