/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11182
  Mehta & Mukherjee — kSZ Galaxy/Electron Scale-Dependent Bias & Transverse Power Spectrum
  (20 theorems, Init-only).
-/

namespace KszBiasPowerSpectrum

def biasSq (b0 bz z k : Int) : Int := b0 + bz * z * (k * k)

def matterPow (bDeltaSq pBar : Int) : Int := bDeltaSq * pBar

def kszPerpPow (bDeltaSq bESq pBar : Int) : Int := bDeltaSq * bESq * matterPow bDeltaSq pBar

theorem ksz_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem biasSq_even_k (b0 bz z k : Int) : biasSq b0 bz z (-k) = biasSq b0 bz z k := by
  unfold biasSq
  rw [Int.neg_mul_neg]

theorem biasSq_large_scale (b0 bz z : Int) : biasSq b0 bz z 0 = b0 := by
  unfold biasSq
  rw [Int.mul_zero 0, Int.mul_zero (bz * z), Int.add_zero]

theorem biasSq_z0 (b0 bz k : Int) : biasSq b0 bz 0 k = b0 := by
  unfold biasSq
  rw [Int.mul_zero bz, Int.zero_mul (k * k), Int.add_zero]

theorem biasSq_ge_b0 {b0 bz z k : Int} (hbz : 0 <= bz) (hz : 0 <= z) :
    b0 <= biasSq b0 bz z k := by
  unfold biasSq
  have h1 := Int.add_le_add_left (Int.mul_nonneg (Int.mul_nonneg hbz hz) (ksz_sq_nonneg k)) b0
  rw [Int.add_zero] at h1
  exact h1

theorem biasSq_nonneg {b0 bz z k : Int} (hb0 : 0 <= b0) (hbz : 0 <= bz) (hz : 0 <= z) :
    0 <= biasSq b0 bz z k :=
  Int.le_trans hb0 (biasSq_ge_b0 hbz hz)

theorem biasSq_mono_b0 {b1 b2 bz z k : Int} (hb : b1 <= b2) :
    biasSq b1 bz z k <= biasSq b2 bz z k := by
  unfold biasSq
  exact Int.add_le_add_right hb (bz * z * (k * k))

theorem biasSq_mono_z {b0 bz z1 z2 k : Int} (hbz : 0 <= bz) (hz : z1 <= z2) :
    biasSq b0 bz z1 k <= biasSq b0 bz z2 k := by
  unfold biasSq
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hz hbz) (ksz_sq_nonneg k)) b0

theorem biasSq_mono_k {b0 bz z k1 k2 : Int} (hbz : 0 <= bz) (hz : 0 <= z) (hk0 : 0 <= k1) (hk : k1 <= k2) :
    biasSq b0 bz z k1 <= biasSq b0 bz z k2 := by
  unfold biasSq
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul hk hk hk0 (Int.le_trans hk0 hk)) (Int.mul_nonneg hbz hz)) b0

theorem biasSq_scale_z (k0 b0 bz z k : Int) :
    biasSq (k0 * b0) bz (k0 * z) k = k0 * biasSq b0 bz z k := by
  unfold biasSq
  have h1 : bz * (k0 * z) * (k * k) = k0 * (bz * z * (k * k)) := by
    rw [<- Int.mul_assoc bz k0 z, Int.mul_comm bz k0, Int.mul_assoc k0 bz z]
    rw [Int.mul_assoc k0 (bz * z) (k * k)]
  rw [h1, <- Int.mul_add k0 b0 (bz * z * (k * k))]

theorem kszPerpPow_factored (bDeltaSq bESq pBar : Int) :
    kszPerpPow bDeltaSq bESq pBar = bDeltaSq * bDeltaSq * bESq * pBar := by
  unfold kszPerpPow matterPow
  rw [<- Int.mul_assoc (bDeltaSq * bESq) bDeltaSq pBar]
  rw [Int.mul_assoc bDeltaSq bESq bDeltaSq, Int.mul_comm bESq bDeltaSq, <- Int.mul_assoc bDeltaSq bDeltaSq bESq]

theorem kszPerpPow_nonneg {bDeltaSq bESq pBar : Int} (hbe : 0 <= bESq) (hp : 0 <= pBar) :
    0 <= kszPerpPow bDeltaSq bESq pBar := by
  rw [kszPerpPow_factored]
  exact Int.mul_nonneg (Int.mul_nonneg (ksz_sq_nonneg bDeltaSq) hbe) hp

theorem kszPerpPow_even_bDelta (bDeltaSq bESq pBar : Int) :
    kszPerpPow (-bDeltaSq) bESq pBar = kszPerpPow bDeltaSq bESq pBar := by
  rw [kszPerpPow_factored, kszPerpPow_factored, Int.neg_mul_neg]

theorem kszPerpPow_zero_matter (bDeltaSq bESq : Int) :
    kszPerpPow bDeltaSq bESq 0 = 0 := by
  unfold kszPerpPow matterPow
  rw [Int.mul_zero bDeltaSq, Int.mul_zero (bDeltaSq * bESq)]

theorem kszPerpPow_zero_electron (bDeltaSq pBar : Int) :
    kszPerpPow bDeltaSq 0 pBar = 0 := by
  rw [kszPerpPow_factored, Int.mul_zero (bDeltaSq * bDeltaSq), Int.zero_mul pBar]

theorem kszPerpPow_mono_pBar {bDeltaSq bESq p1 p2 : Int} (hbe : 0 <= bESq) (hp : p1 <= p2) :
    kszPerpPow bDeltaSq bESq p1 <= kszPerpPow bDeltaSq bESq p2 := by
  rw [kszPerpPow_factored, kszPerpPow_factored]
  exact Int.mul_le_mul_of_nonneg_left hp (Int.mul_nonneg (ksz_sq_nonneg bDeltaSq) hbe)

theorem kszPerpPow_mono_be {bDeltaSq e1 e2 pBar : Int} (hp : 0 <= pBar) (he : e1 <= e2) :
    kszPerpPow bDeltaSq e1 pBar <= kszPerpPow bDeltaSq e2 pBar := by
  rw [kszPerpPow_factored, kszPerpPow_factored]
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left he (ksz_sq_nonneg bDeltaSq)) hp

theorem biasSq_sample : biasSq 2 1 2 3 = 20 := rfl

theorem kszPerpPow_sample : kszPerpPow 3 2 5 = 90 := rfl

theorem matterPow_sample : matterPow 4 7 = 28 := rfl

end KszBiasPowerSpectrum
