/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11112
  Qu et al. — ActionTTT Signed Obstacle Clearance & Linearized Step Loss
  (20 theorems, Init-only).
-/

namespace ActionTttClearanceBounds

def clearGap (d r : Int) : Int := d * d - r * r

def tttLossDelta (e step : Int) : Int := (e - step) * (e - step) - e * e

def ntStepGap (e eta th g : Int) : Int := e - eta * th * g

theorem ttt_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem clearGap_factored (d r : Int) : clearGap d r = (d - r) * (d + r) := by
  unfold clearGap
  rw [Int.sub_mul d r (d + r), Int.mul_add d d r, Int.mul_add r d r, Int.mul_comm r d]
  rw [@Int.sub_eq_add_neg (d * d + d * r) (d * r + r * r), @Int.neg_add (d * r) (r * r)]
  rw [Int.add_assoc (d * d) (d * r) (-(d * r) + -(r * r)), <- Int.add_assoc (d * r) (-(d * r)) (-(r * r))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (d * d) (r * r)]

theorem clearGap_symm (d r : Int) : clearGap (-d) r = clearGap d r := by
  unfold clearGap
  rw [Int.neg_mul_neg]

theorem clearGap_anti_symm (d r : Int) : clearGap r d = -(clearGap d r) := by
  unfold clearGap
  rw [@Int.neg_sub (d * d) (r * r)]

theorem clearGap_zero (d : Int) : clearGap d 0 = d * d := by
  unfold clearGap
  rw [Int.mul_zero, Int.sub_zero]

theorem clearGap_self (d : Int) : clearGap d d = 0 := by
  unfold clearGap
  exact Int.sub_self (d * d)

theorem clearGap_nonneg {d r : Int} (hd : 0 <= d) (hr : 0 <= r) (hle : r <= d) : 0 <= clearGap d r := by
  rw [clearGap_factored]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hle) (Int.add_nonneg hd hr)

theorem clearGap_pos {d r : Int} (hr : 0 <= r) (hlt : r < d) : 0 < clearGap d r := by
  rw [clearGap_factored]
  have h1 : 0 < d - r := Int.sub_pos_of_lt hlt
  have h2 : 0 < d + r := Int.add_pos_of_pos_of_nonneg (Int.lt_of_le_of_lt hr hlt) hr
  exact Int.mul_pos h1 h2

theorem clearGap_nonpos {d r : Int} (hd : 0 <= d) (hr : 0 <= r) (hle : d <= r) : clearGap d r <= 0 := by
  have hge := clearGap_nonneg hr hd hle
  rw [clearGap_anti_symm] at hge
  have hn := Int.neg_le_neg hge
  rw [Int.neg_zero, Int.neg_neg] at hn
  exact hn

theorem clearGap_scale (k d r : Int) : clearGap (k * d) (k * r) = k * k * clearGap d r := by
  unfold clearGap
  have hk : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hk d, hk r, <- Int.mul_sub (k * k) (d * d) (r * r)]

theorem clearGap_mono_dist {d1 d2 r : Int} (hd1 : 0 <= d1) (h12 : d1 <= d2) : clearGap d1 r <= clearGap d2 r := by
  unfold clearGap
  have hd2 : 0 <= d2 := Int.le_trans hd1 h12
  have hsq : d1 * d1 <= d2 * d2 := Int.mul_le_mul h12 h12 hd1 hd2
  exact Int.sub_le_sub_right hsq (r * r)

theorem tttLossDelta_factored (e step : Int) : tttLossDelta e step = step * (step - 2 * e) := by
  unfold tttLossDelta
  rw [Int.sub_mul e step (e - step), Int.mul_sub e e step, Int.mul_sub step e step, Int.mul_comm step e]
  rw [Int.two_mul e, Int.mul_sub step step (e + e), Int.mul_add step e e, Int.mul_comm step e]
  rw [@Int.sub_eq_add_neg (e * e) (e * step), @Int.sub_eq_add_neg (e * step) (step * step)]
  rw [@Int.sub_eq_add_neg (e * e + -(e * step)) (e * step + -(step * step)), @Int.neg_add (e * step) (-(step * step)), Int.neg_neg]
  rw [@Int.sub_eq_add_neg (e * e + -(e * step) + (-(e * step) + step * step)) (e * e)]
  rw [Int.add_assoc (e * e) (-(e * step)) (-(e * step) + step * step)]
  rw [Int.add_comm (e * e) (-(e * step) + (-(e * step) + step * step))]
  rw [Int.add_assoc (-(e * step) + (-(e * step) + step * step)) (e * e) (-(e * e))]
  rw [Int.add_right_neg, Int.add_zero]
  rw [@Int.sub_eq_add_neg (step * step) (e * step + e * step), @Int.neg_add (e * step) (e * step)]
  rw [<- Int.add_assoc (-(e * step)) (-(e * step)) (step * step), Int.add_comm (-(e * step) + -(e * step)) (step * step)]

theorem tttLossDelta_zero (e : Int) : tttLossDelta e 0 = 0 := by
  rw [tttLossDelta_factored, Int.zero_mul]

theorem tttLossDelta_double (e : Int) : tttLossDelta e (2 * e) = 0 := by
  rw [tttLossDelta_factored, Int.sub_self, Int.mul_zero]

theorem tttLossDelta_min_at_e (e : Int) : tttLossDelta e e = -(e * e) := by
  unfold tttLossDelta
  rw [Int.sub_self, Int.zero_mul, Int.zero_sub]

theorem tttLossDelta_nonpos {e step : Int} (hs : 0 <= step) (hb : step <= 2 * e) : tttLossDelta e step <= 0 := by
  rw [tttLossDelta_factored]
  have hn : 0 <= -(step * (step - 2 * e)) := by
    rw [<- Int.mul_neg step (step - 2 * e), @Int.neg_sub step (2 * e)]
    exact Int.mul_nonneg hs (Int.sub_nonneg_of_le hb)
  have hle := Int.neg_le_neg hn
  rw [Int.neg_zero, Int.neg_neg] at hle
  exact hle

theorem tttLossDelta_strict_dec {e step : Int} (hs : 0 < step) (hb : step < 2 * e) : tttLossDelta e step < 0 := by
  rw [tttLossDelta_factored]
  have hp : 0 < -(step * (step - 2 * e)) := by
    rw [<- Int.mul_neg step (step - 2 * e), @Int.neg_sub step (2 * e)]
    exact Int.mul_pos hs (Int.sub_pos_of_lt hb)
  have hlt := Int.neg_lt_neg hp
  rw [Int.neg_zero, Int.neg_neg] at hlt
  exact hlt

theorem ttt_new_sq_nonneg (e step : Int) : 0 <= (e - step) * (e - step) :=
  ttt_sq_nonneg (e - step)

theorem tttLossDelta_ge_neg_sq (e step : Int) : -(e * e) <= tttLossDelta e step := by
  unfold tttLossDelta
  have h := Int.sub_le_sub_right (ttt_sq_nonneg (e - step)) (e * e)
  rw [Int.zero_sub] at h
  exact h

theorem ntStepGap_zero_eta (e th g : Int) : ntStepGap e 0 th g = e := by
  unfold ntStepGap
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero]

end ActionTttClearanceBounds
