/-
  arXiv:2612.10901 — Thermoresistive Membrane Thermal Divider, Bridge & Radiation Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ThermoresistiveDividerBound

def thNum (pa rL rF : Int) : Int := pa * (rL * rF)

def thDen (rL rP rF : Int) : Int := rL + rP + rF

def bridgeNum (vd dR : Int) : Int := vd * dR

def radDiff (t0 dT : Int) : Int := (t0 + dT) * (t0 + dT) * (t0 + dT) * (t0 + dT) - t0 * t0 * t0 * t0

def radLin (t0 dT : Int) : Int := 4 * (t0 * t0 * t0) * dT

theorem tr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem thNum_nonneg {pa rL rF : Int} (hp : 0 <= pa) (hl : 0 <= rL) (hf : 0 <= rF) :
    0 <= thNum pa rL rF :=
  Int.mul_nonneg hp (Int.mul_nonneg hl hf)

theorem thNum_zero_power (rL rF : Int) : thNum 0 rL rF = 0 := by
  unfold thNum
  rw [Int.zero_mul]

theorem thNum_comm_res (pa rL rF : Int) : thNum pa rF rL = thNum pa rL rF := by
  unfold thNum
  rw [Int.mul_comm rF rL]

theorem thDen_ge_frame {rL rP rF : Int} (hl : 0 <= rL) (hp : 0 <= rP) :
    rF <= thDen rL rP rF := by
  unfold thDen
  have h := Int.add_le_add_right (Int.add_nonneg hl hp) rF
  rw [Int.zero_add] at h
  exact h

theorem thDen_ge_loss {rL rP rF : Int} (hp : 0 <= rP) (hf : 0 <= rF) :
    rL <= thDen rL rP rF := by
  unfold thDen
  have h := Int.add_le_add_left (Int.add_nonneg hp hf) rL
  rw [Int.add_zero, <- Int.add_assoc rL rP rF] at h
  exact h

theorem thDen_pos {rL rP rF : Int} (hl : 0 < rL) (hp : 0 <= rP) (hf : 0 <= rF) :
    0 < thDen rL rP rF :=
  Int.lt_of_lt_of_le hl (thDen_ge_loss hp hf)

theorem thNum_le_loss_scaled {pa rL rP rF : Int}
    (hp : 0 <= pa) (hl : 0 <= rL) (hpR : 0 <= rP) (_hf : 0 <= rF) :
    thNum pa rL rF <= (pa * rL) * thDen rL rP rF := by
  unfold thNum
  rw [<- Int.mul_assoc pa rL rF]
  exact Int.mul_le_mul_of_nonneg_left (thDen_ge_frame hl hpR) (Int.mul_nonneg hp hl)

theorem thNum_le_frame_scaled {pa rL rP rF : Int}
    (hp : 0 <= pa) (_hl : 0 <= rL) (hpR : 0 <= rP) (hf : 0 <= rF) :
    thNum pa rL rF <= (pa * rF) * thDen rL rP rF := by
  rw [thNum_comm_res]
  unfold thNum
  rw [<- Int.mul_assoc pa rF rL]
  exact Int.mul_le_mul_of_nonneg_left (thDen_ge_loss hpR hf) (Int.mul_nonneg hp hf)

theorem bridgeNum_zero_dr (vd : Int) : bridgeNum vd 0 = 0 := by
  unfold bridgeNum
  rw [Int.mul_zero]

theorem bridgeNum_odd_dr (vd dR : Int) : bridgeNum vd (-dR) = -bridgeNum vd dR := by
  unfold bridgeNum
  rw [Int.mul_neg]

theorem bridgeNum_pair_cancel (vd dR : Int) : bridgeNum vd dR + bridgeNum vd (-dR) = 0 := by
  rw [bridgeNum_odd_dr]
  exact Int.add_right_neg (bridgeNum vd dR)

theorem bridgeNum_scale (k vd dR : Int) : bridgeNum (k * vd) dR = k * bridgeNum vd dR := by
  unfold bridgeNum
  rw [Int.mul_assoc k vd dR]

theorem bridgeNum_mono_dr {vd d1 d2 : Int} (hv : 0 <= vd) (hd : d1 <= d2) :
    bridgeNum vd d1 <= bridgeNum vd d2 :=
  Int.mul_le_mul_of_nonneg_left hd hv

theorem radDiff_zero_dT (t0 : Int) : radDiff t0 0 = 0 := by
  unfold radDiff
  rw [Int.add_zero]
  exact Int.sub_self (t0 * t0 * t0 * t0)

theorem radDiff_at_zero_t0 (dT : Int) : radDiff 0 dT = dT * dT * dT * dT := by
  unfold radDiff
  have hz : (0 : Int) * 0 * 0 * 0 = 0 := rfl
  rw [Int.zero_add, hz, Int.sub_zero]

theorem radLin_zero_dT (t0 : Int) : radLin t0 0 = 0 := by
  unfold radLin
  rw [Int.mul_zero]

theorem radLin_nonneg {t0 dT : Int} (ht : 0 <= t0) (hd : 0 <= dT) : 0 <= radLin t0 dT :=
  Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 4) (Int.mul_nonneg (Int.mul_nonneg ht ht) ht)) hd

theorem radDiff_nonneg {t0 dT : Int} (ht : 0 <= t0) (hd : 0 <= dT) : 0 <= radDiff t0 dT := by
  unfold radDiff
  have hle : t0 <= t0 + dT := by
    have h := Int.add_le_add_left hd t0
    rw [Int.add_zero] at h
    exact h
  have h2 : t0 * t0 <= (t0 + dT) * (t0 + dT) := Int.mul_le_mul hle hle ht (Int.le_trans ht hle)
  have h3 : t0 * t0 * t0 <= (t0 + dT) * (t0 + dT) * (t0 + dT) :=
    Int.mul_le_mul h2 hle ht (Int.mul_nonneg (Int.le_trans ht hle) (Int.le_trans ht hle))
  have h4 : t0 * t0 * t0 * t0 <= (t0 + dT) * (t0 + dT) * (t0 + dT) * (t0 + dT) :=
    Int.mul_le_mul h3 hle ht (Int.mul_nonneg (Int.mul_nonneg (Int.le_trans ht hle) (Int.le_trans ht hle)) (Int.le_trans ht hle))
  exact Int.sub_nonneg_of_le h4

theorem thNum_scale_pa (k pa rL rF : Int) : thNum (k * pa) rL rF = k * thNum pa rL rF := by
  unfold thNum
  rw [Int.mul_assoc k pa (rL * rF)]

end ThermoresistiveDividerBound
