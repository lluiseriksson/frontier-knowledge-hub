/-
  arXiv:2612.10903 — mmWave RIS Cascaded Gain, Allocation Monotonicity & Kinematic Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RisAllocationGainSnr

def cascGain (gRis gUr gRb : Int) : Int := gRis * gUr * gRb

def totalGain (gDir x casc : Int) : Int := gDir + x * casc

def rxPower (pS gTot : Int) : Int := pS * gTot

def covSlack (uNum covCount : Int) : Int := uNum - covCount

def stepNormSq (v dt : Int) : Int := (v * dt) * (v * dt)

theorem ris_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem cascGain_nonneg {gRis gUr gRb : Int}
    (hg : 0 <= gRis) (hu : 0 <= gUr) (hr : 0 <= gRb) : 0 <= cascGain gRis gUr gRb :=
  Int.mul_nonneg (Int.mul_nonneg hg hu) hr

theorem cascGain_pos {gRis gUr gRb : Int}
    (hg : 0 < gRis) (hu : 0 < gUr) (hr : 0 < gRb) : 0 < cascGain gRis gUr gRb :=
  Int.mul_pos (Int.mul_pos hg hu) hr

theorem cascGain_zero_gRis (gUr gRb : Int) : cascGain 0 gUr gRb = 0 := by
  unfold cascGain
  rw [Int.zero_mul, Int.zero_mul]

theorem cascGain_zero_hop (gRis gUr : Int) : cascGain gRis gUr 0 = 0 := by
  unfold cascGain
  rw [Int.mul_zero]

theorem cascGain_mono_gRis {g1 g2 gUr gRb : Int} (hu : 0 <= gUr) (hr : 0 <= gRb) (hg : g1 <= g2) :
    cascGain g1 gUr gRb <= cascGain g2 gUr gRb := by
  unfold cascGain
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hg hu) hr

theorem totalGain_ge_direct {gDir x casc : Int} (hx : 0 <= x) (hc : 0 <= casc) :
    gDir <= totalGain gDir x casc := by
  unfold totalGain
  have h := Int.add_le_add_left (Int.mul_nonneg hx hc) gDir
  rw [Int.add_zero] at h
  exact h

theorem totalGain_unallocated (gDir casc : Int) : totalGain gDir 0 casc = gDir := by
  unfold totalGain
  rw [Int.zero_mul, Int.add_zero]

theorem totalGain_active (gDir casc : Int) : totalGain gDir 1 casc = gDir + casc := by
  unfold totalGain
  rw [Int.one_mul]

theorem totalGain_mono_x {gDir x1 x2 casc : Int} (hc : 0 <= casc) (hx : x1 <= x2) :
    totalGain gDir x1 casc <= totalGain gDir x2 casc := by
  unfold totalGain
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hx hc) gDir

theorem totalGain_mono_dir {d1 d2 x casc : Int} (hd : d1 <= d2) :
    totalGain d1 x casc <= totalGain d2 x casc :=
  Int.add_le_add_right hd (x * casc)

theorem rxPower_nonneg {pS gTot : Int} (hp : 0 <= pS) (hg : 0 <= gTot) :
    0 <= rxPower pS gTot :=
  Int.mul_nonneg hp hg

theorem rxPower_mono_gain {pS g1 g2 : Int} (hp : 0 <= pS) (hg : g1 <= g2) :
    rxPower pS g1 <= rxPower pS g2 :=
  Int.mul_le_mul_of_nonneg_left hg hp

theorem rxPower_split (pS gDir x casc : Int) :
    rxPower pS (totalGain gDir x casc) = rxPower pS gDir + pS * (x * casc) := by
  unfold rxPower totalGain
  rw [Int.mul_add pS gDir (x * casc)]

theorem covSlack_nonneg {uNum covCount : Int} (h : covCount <= uNum) :
    0 <= covSlack uNum covCount :=
  Int.sub_nonneg_of_le h

theorem covSlack_full_cov (uNum : Int) : covSlack uNum uNum = 0 := Int.sub_self uNum

theorem covSlack_zero_cov (uNum : Int) : covSlack uNum 0 = uNum := Int.sub_zero uNum

theorem stepNormSq_nonneg (v dt : Int) : 0 <= stepNormSq v dt := ris_sq_nonneg (v * dt)

theorem stepNormSq_zero_v (dt : Int) : stepNormSq 0 dt = 0 := by
  unfold stepNormSq
  rw [Int.zero_mul, Int.mul_zero]

theorem stepNormSq_even (v dt : Int) : stepNormSq (-v) dt = stepNormSq v dt := by
  unfold stepNormSq
  rw [Int.neg_mul, Int.neg_mul_neg]

end RisAllocationGainSnr
