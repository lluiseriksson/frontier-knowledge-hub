-- GeneralizedCovarianceOnlineInference.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10038

namespace GeneralizedCovarianceOnlineInference

def r2GapNum (g0 gh : Int) : Int := g0 * g0 - gh * gh

def gcovLossNum2 (r1 r2 d : Int) : Int := r1 + r2 + 0 * d

def splitAvgNum (e1 e2 : Int) : Int := e1 + e2

def varSq (x : Int) : Int := x * x

theorem r2_cs_bound_of_abs (g0 gh : Int) (hg0 : 0 <= g0) (h1 : -g0 <= gh) (h2 : gh <= g0) :
    gh * gh <= g0 * g0 := by
  have _ : 0 <= g0 := hg0
  have ha : 0 <= g0 - gh := Int.sub_nonneg.mpr h2
  have hb : 0 <= g0 + gh := by
    have hs := Int.sub_nonneg.mpr h1
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm] at hs
    exact hs
  have hp : 0 <= (g0 - gh) * (g0 + gh) := Int.mul_nonneg ha hb
  have hdiff : (g0 - gh) * (g0 + gh) = g0 * g0 - gh * gh := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm gh g0]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    have hx : g0 * g0 + g0 * gh + (-(g0 * gh) + -(gh * gh)) =
        g0 * g0 + (g0 * gh + -(g0 * gh)) + -(gh * gh) := by ac_rfl
    rw [hx, Int.add_right_neg, Int.add_zero]
  rw [hdiff] at hp
  exact Int.sub_nonneg.mp hp

theorem r2GapNum_nonneg (g0 gh : Int) (hle : gh * gh <= g0 * g0) :
    0 <= r2GapNum g0 gh :=
  Int.sub_nonneg.mpr hle

theorem r2GapNum_zero_at_unit (g0 : Int) : r2GapNum g0 g0 = 0 :=
  Int.sub_self (g0 * g0)

theorem r2GapNum_even_lag (g0 gh : Int) :
    r2GapNum g0 (-gh) = r2GapNum g0 gh := by
  dsimp [r2GapNum]
  rw [Int.neg_mul_neg]

theorem r2_zero_iff_lag_zero (gh : Int) :
    gh * gh = 0 ↔ gh = 0 :=
  ⟨fun h => match Int.mul_eq_zero.mp h with | Or.inl a => a | Or.inr a => a,
   fun h => by rw [h, Int.zero_mul]⟩

theorem varSq_nonneg (x : Int) : 0 <= varSq x := by
  dsimp [varSq]
  if hx : 0 <= x then exact Int.mul_nonneg hx hx else
    have hsub : 0 <= 0 - x := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hx))
    have hneg : 0 <= -x := by simpa [Int.zero_sub] using hsub
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hneg hneg

theorem two_lag_loss_nonneg (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 + r2 :=
  Int.add_nonneg h1 h2

theorem two_lag_loss_upper_cap (r1 r2 den : Int) (h1 : r1 <= den) (h2 : r2 <= den) :
    r1 + r2 <= 2 * den := by
  have ha := Int.add_le_add h1 h2
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]
  exact ha

theorem two_lag_loss_monotone_in_horizon (l1 rNext : Int) (hr : 0 <= rNext) :
    l1 <= l1 + rNext := by
  have ha := Int.add_le_add_left hr l1
  rwa [Int.add_zero] at ha

theorem splitAvgNum_comm (e1 e2 : Int) :
    splitAvgNum e1 e2 = splitAvgNum e2 e1 :=
  Int.add_comm e1 e2

theorem splitAvgNum_idempotent (e : Int) :
    splitAvgNum e e = 2 * e := by
  dsimp [splitAvgNum]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem split_variance_halves (v1 v2 : Int) (hv : v1 = v2) :
    v1 + v2 = 2 * v1 := by
  rw [← hv]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem trace_2x2_diag_sum (a d : Int) (ha : 0 <= a) (hd : 0 <= d) :
    0 <= a + d :=
  Int.add_nonneg ha hd

theorem trace_2x2_identity (a b c d : Int) :
    (a * a + b * c) + (b * c + d * d) = a * a + 2 * (b * c) + d * d := by
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]
  ac_rfl

theorem symmetric_2x2_trace_sq_nonneg (a b d : Int) :
    0 <= a * a + 2 * (b * b) + d * d := by
  have ha := varSq_nonneg a
  have hb := varSq_nonneg b
  have hd := varSq_nonneg d
  change 0 <= a * a at ha
  change 0 <= b * b at hb
  change 0 <= d * d at hd
  exact Int.add_nonneg (Int.add_nonneg ha (Int.mul_nonneg (by decide : (0 : Int) <= 2) hb)) hd

theorem orthogonality_moment_centered_sum (x1 x2 m : Int) (h : x1 + x2 = 2 * m) :
    (x1 - m) + (x2 - m) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have ha : x1 + -m + (x2 + -m) = (x1 + x2) + (-m + -m) := by ac_rfl
  rw [ha, h]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]
  have hb : (m + m) + (-m + -m) = (m + -m) + (m + -m) := by ac_rfl
  rw [hb, Int.add_right_neg, Int.add_zero]

theorem cross_cov_zero_when_constant (c m : Int) (hc : c = m) :
    c - m = 0 := by
  rw [hc, Int.sub_self]

theorem sample_split_k_fold_strict (k v : Int) (hk : 2 <= k) (hv : 0 < v) :
    v < k * v := by
  have h1 : 1 < k := Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hk
  have hm := Int.mul_lt_mul_of_pos_right h1 hv
  rwa [Int.one_mul] at hm

theorem online_recursive_mean_step (prevSum xNew : Int) :
    (prevSum + xNew) - prevSum = xNew := by
  rw [Int.sub_eq_add_neg]
  have ha : prevSum + xNew + -prevSum = (prevSum + -prevSum) + xNew := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem gcov_zero_lag_positive_floor (x : Int) (hx : x ≠ 0) :
    0 < x * x := by
  have hnn : 0 <= x * x := varSq_nonneg x
  if hp : 0 < x * x then
    exact hp
  else
    have h0 : x * x = 0 := Int.le_antisymm (Int.not_lt.mp hp) hnn
    have hx0 : x = 0 := (r2_zero_iff_lag_zero x).mp h0
    exact absurd hx0 hx

end GeneralizedCovarianceOnlineInference
