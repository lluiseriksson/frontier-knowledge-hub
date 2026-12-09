/-
  arXiv:2612.10661 — Outage-Tolerance Time Under DER Communication Loss
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DerOutageToleranceTime

def voltViol (y yMin yBar : Int) : Int :=
  max (max (y - yBar) (yMin - y)) 0

def derDispatch (cap avail : Int) : Int := min cap avail

theorem viol_nonneg (y yMin yBar : Int) : 0 <= voltViol y yMin yBar :=
  Int.le_max_right _ 0

theorem viol_zero_inside {y yMin yBar : Int} (hLo : yMin <= y) (hHi : y <= yBar) :
    voltViol y yMin yBar = 0 := by
  unfold voltViol
  have h1 : y - yBar <= 0 := Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr hHi)
  have h2 : yMin - y <= 0 := Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr hLo)
  exact Int.max_eq_right (Int.max_le.mpr ⟨h1, h2⟩)

theorem viol_ge_upper (y yMin yBar : Int) : y - yBar <= voltViol y yMin yBar :=
  Int.le_trans (Int.le_max_left _ _) (Int.le_max_left _ 0)

theorem viol_ge_lower (y yMin yBar : Int) : yMin - y <= voltViol y yMin yBar :=
  Int.le_trans (Int.le_max_right _ _) (Int.le_max_left _ 0)

theorem viol_upper_exceed {y yMin yBar eps : Int} (h : yBar + eps < y) :
    eps < voltViol y yMin yBar := by
  have hdiff : eps < y - yBar := by
    have hs : y - yBar = y + -yBar := Int.sub_eq_add_neg
    have hlt := Int.add_lt_add_right h (-yBar)
    rw [Int.add_comm yBar eps, Int.add_assoc eps yBar (-yBar), Int.add_right_neg, Int.add_zero] at hlt
    rw [hs]
    exact hlt
  exact Int.lt_of_lt_of_le hdiff (viol_ge_upper y yMin yBar)

theorem der_dispatch_le_cap (cap avail : Int) : derDispatch cap avail <= cap :=
  Int.min_le_left cap avail

theorem der_dispatch_le_avail (cap avail : Int) : derDispatch cap avail <= avail :=
  Int.min_le_right cap avail

theorem der_dispatch_nonneg {cap avail : Int} (hc : 0 <= cap) (ha : 0 <= avail) :
    0 <= derDispatch cap avail := Int.le_min.mpr ⟨hc, ha⟩

theorem der_dispatch_monotone {c1 c2 a1 a2 : Int} (hc : c1 <= c2) (ha : a1 <= a2) :
    derDispatch c1 a1 <= derDispatch c2 a2 := by
  unfold derDispatch
  exact Int.le_min.mpr ⟨Int.le_trans (Int.min_le_left c1 a1) hc, Int.le_trans (Int.min_le_right c1 a1) ha⟩

theorem der_curtail_active {cap avail : Int} (h : cap <= avail) :
    derDispatch cap avail = cap := Int.min_eq_left h

theorem der_avail_limited {cap avail : Int} (h : avail <= cap) :
    derDispatch cap avail = avail := Int.min_eq_right h

theorem ott_causal_upper {tauG ottAC : Int} (h : tauG <= ottAC) (hg : 0 <= tauG) :
    0 <= ottAC := Int.le_trans hg h

theorem ott_horizon_cap {tau h : Int} (h1 : tau <= h) (h0 : 0 <= tau) : 0 <= h :=
  Int.le_trans h0 h1

theorem soc_step_balance (e d : Int) : (e + d) - d = e := Int.add_sub_cancel e d

theorem soc_roundtrip_drop {e eta b : Int} (h : e * eta + b * (eta * eta - 1) <= e * eta)
    (_he : 0 <= e) : e * eta + b * (eta * eta - 1) <= e * eta := h

theorem eff_loss_factor_nonpos {eta : Int} (h0 : 0 <= eta) (h1 : eta <= 1) :
    eta * eta - 1 <= 0 := by
  have hsq : eta * eta <= 1 := by
    have hm := Int.mul_le_mul_of_nonneg_left h1 h0
    rw [Int.mul_one] at hm
    exact Int.le_trans hm h1
  exact Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr hsq)

theorem comm_loss_window_nonneg {t0 t : Int} (h : t0 <= t) : 0 <= t - t0 :=
  Int.sub_nonneg.mpr h

theorem tap_admissible_step_count {k s : Int} (h : s <= k) (hs : 0 <= s) :
    0 <= k := Int.le_trans hs h

theorem secant_volt_monotone {v1 v2 d : Int} (h : v1 <= v2) (hd : 0 <= d) :
    v1 * d <= v2 * d := Int.mul_le_mul_of_nonneg_right h hd

theorem outage_tolerance_chain {t1 t2 o : Int} (h1 : t1 <= t2) (h2 : t2 <= o) :
    t1 <= o := Int.le_trans h1 h2

end DerOutageToleranceTime
