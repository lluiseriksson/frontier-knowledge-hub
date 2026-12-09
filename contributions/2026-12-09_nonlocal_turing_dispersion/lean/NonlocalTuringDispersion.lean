/-
  arXiv:2612.10854 — Non-Local Competition Pattern-Formation Dispersion & Threshold Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NonlocalTuringDispersion

def dispRate (sVal derivRatio cPrime phiHat diffK kSq : Int) : Int :=
  sVal * (derivRatio - cPrime * phiHat) - diffK * kSq

def turingNumer (derivRatio cPrime phiMin : Int) : Int :=
  derivRatio - cPrime * phiMin

def dThresholdGap (sVal derivRatio cPrime phiMin diffK kSq : Int) : Int :=
  sVal * (derivRatio - cPrime * phiMin) - diffK * kSq

def hopfTrace (a11 a22 : Int) : Int := a11 + a22

theorem dispRate_zero_diff (sVal derivRatio cPrime phiHat kSq : Int) :
    dispRate sVal derivRatio cPrime phiHat 0 kSq = sVal * (derivRatio - cPrime * phiHat) := by
  unfold dispRate
  rw [Int.zero_mul, Int.sub_zero]

theorem dispRate_zero_k (sVal derivRatio cPrime phiHat diffK : Int) :
    dispRate sVal derivRatio cPrime phiHat diffK 0 = sVal * (derivRatio - cPrime * phiHat) := by
  unfold dispRate
  rw [Int.mul_zero, Int.sub_zero]

theorem dispRate_zero_s (derivRatio cPrime phiHat diffK kSq : Int) :
    dispRate 0 derivRatio cPrime phiHat diffK kSq = -(diffK * kSq) := by
  unfold dispRate
  rw [Int.zero_mul, Int.zero_sub]

theorem dispRate_anti_diff {s dr c p d1 d2 kSq : Int} (hk : 0 <= kSq) (hd : d1 <= d2) :
    dispRate s dr c p d2 kSq <= dispRate s dr c p d1 kSq := by
  unfold dispRate
  rw [@Int.sub_eq_add_neg (s * (dr - c * p)) (d2 * kSq), @Int.sub_eq_add_neg (s * (dr - c * p)) (d1 * kSq)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hd hk)) (s * (dr - c * p))

theorem dispRate_anti_kSq {s dr c p diffK k1 k2 : Int} (hd : 0 <= diffK) (hk : k1 <= k2) :
    dispRate s dr c p diffK k2 <= dispRate s dr c p diffK k1 := by
  unfold dispRate
  rw [@Int.sub_eq_add_neg (s * (dr - c * p)) (diffK * k2), @Int.sub_eq_add_neg (s * (dr - c * p)) (diffK * k1)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hk hd)) (s * (dr - c * p))

theorem dispRate_mono_deriv {s dr1 dr2 c p dK kSq : Int} (hs : 0 <= s) (hdr : dr1 <= dr2) :
    dispRate s dr1 c p dK kSq <= dispRate s dr2 c p dK kSq := by
  unfold dispRate
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hdr (c * p)) hs) (dK * kSq)

theorem dispRate_le_turing_cap {s dr c pMin pHat dK kSq : Int}
    (hs : 0 <= s) (hc : 0 <= c) (hp : pMin <= pHat) :
    dispRate s dr c pHat dK kSq <= dThresholdGap s dr c pMin dK kSq := by
  unfold dispRate dThresholdGap
  have h1 : dr - c * pHat <= dr - c * pMin := by
    rw [@Int.sub_eq_add_neg dr (c * pHat), @Int.sub_eq_add_neg dr (c * pMin)]
    exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hp hc)) dr
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h1 hs) (dK * kSq)

theorem dispRate_nonpos_when_stable {s dr c pMin pHat dK kSq : Int}
    (hs : 0 <= s) (hc : 0 <= c) (hp : pMin <= pHat)
    (hcap : dThresholdGap s dr c pMin dK kSq <= 0) :
    dispRate s dr c pHat dK kSq <= 0 :=
  Int.le_trans (dispRate_le_turing_cap hs hc hp) hcap

theorem dispRate_stable_of_neg_numer {s dr c p dK kSq : Int}
    (hs : 0 <= s) (hd : 0 <= dK) (hk : 0 <= kSq) (hneg : dr - c * p <= 0) :
    dispRate s dr c p dK kSq <= 0 := by
  unfold dispRate
  have hmul : s * (dr - c * p) <= 0 := by
    have h0 := Int.mul_le_mul_of_nonneg_left hneg hs
    rw [Int.mul_zero] at h0
    exact h0
  have hdk : 0 <= dK * kSq := Int.mul_nonneg hd hk
  rw [@Int.sub_eq_add_neg (s * (dr - c * p)) (dK * kSq)]
  have hres := Int.add_le_add hmul (Int.neg_nonpos_of_nonneg hdk)
  rw [Int.add_zero] at hres
  exact hres

theorem turingNumer_pos_of_lt {dr c pMin : Int} (h : c * pMin < dr) :
    0 < turingNumer dr c pMin :=
  Int.sub_pos.mpr h

theorem turingNumer_mono_dr {d1 d2 c pMin : Int} (h : d1 <= d2) :
    turingNumer d1 c pMin <= turingNumer d2 c pMin :=
  Int.sub_le_sub_right h (c * pMin)

theorem turingNumer_anti_phiMin {dr c p1 p2 : Int} (hc : 0 <= c) (hp : p1 <= p2) :
    turingNumer dr c p2 <= turingNumer dr c p1 := by
  unfold turingNumer
  rw [@Int.sub_eq_add_neg dr (c * p2), @Int.sub_eq_add_neg dr (c * p1)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hp hc)) dr

theorem turingNumer_need_neg_phi {dr c pMin : Int} (hdr : dr <= 0) (hc : 0 <= c) (hp : 0 <= pMin) :
    turingNumer dr c pMin <= 0 := by
  unfold turingNumer
  rw [@Int.sub_eq_add_neg dr (c * pMin)]
  have hres := Int.add_le_add hdr (Int.neg_nonpos_of_nonneg (Int.mul_nonneg hc hp))
  rw [Int.add_zero] at hres
  exact hres

theorem dThresholdGap_eq_sub (s dr c pMin dK kSq : Int) :
    dThresholdGap s dr c pMin dK kSq = s * turingNumer dr c pMin - dK * kSq := rfl

theorem dThresholdGap_pos_below_Dmax {s dr c pMin dK kSq : Int}
    (h : dK * kSq < s * turingNumer dr c pMin) :
    0 < dThresholdGap s dr c pMin dK kSq :=
  Int.sub_pos.mpr h

theorem hopfTrace_comm (a11 a22 : Int) : hopfTrace a11 a22 = hopfTrace a22 a11 :=
  Int.add_comm a11 a22

theorem hopfTrace_nonpos {a11 a22 : Int} (h1 : a11 <= 0) (h2 : a22 <= 0) :
    hopfTrace a11 a22 <= 0 := by
  unfold hopfTrace
  have h := Int.add_le_add h1 h2
  rw [Int.add_zero] at h
  exact h

theorem hopfTrace_add_stability {a11 a22 b : Int} (ht : hopfTrace a11 a22 <= 0) (hb : b <= 0) :
    hopfTrace a11 a22 + b <= 0 := by
  have h := Int.add_le_add ht hb
  rw [Int.add_zero] at h
  exact h

theorem dispRate_scale_s_diff (m s dr c p dK kSq : Int) :
    dispRate (m * s) dr c p (m * dK) kSq = m * dispRate s dr c p dK kSq := by
  unfold dispRate
  rw [Int.mul_assoc m s (dr - c * p), Int.mul_assoc m dK kSq, <- Int.mul_sub m (s * (dr - c * p)) (dK * kSq)]

theorem turingNumer_scale (m dr c pMin : Int) :
    turingNumer (m * dr) (m * c) pMin = m * turingNumer dr c pMin := by
  unfold turingNumer
  rw [Int.mul_assoc m c pMin, <- Int.mul_sub m dr (c * pMin)]

end NonlocalTuringDispersion
