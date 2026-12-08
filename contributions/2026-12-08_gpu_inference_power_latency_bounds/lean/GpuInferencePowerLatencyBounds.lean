/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11374
  Argerich et al. — GPU Inference Load-Power & KV-Cache ITL Bounds
  (20 theorems, Init-only).
-/

namespace GpuInferencePowerLatencyBounds

def loadPower (pIdle pBusy pOff u lf : Int) : Int :=
  pIdle + (pBusy - pIdle) * u + (pOff - pBusy) * lf

def itlScaled (itlBase b ell ellWc mKv : Int) : Int :=
  itlBase + b * (ell - ellWc) * mKv

theorem loadPower_idle (pIdle pBusy pOff : Int) : loadPower pIdle pBusy pOff 0 0 = pIdle := by
  unfold loadPower
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem loadPower_busy_only (pIdle pBusy pOff : Int) : loadPower pIdle pBusy pOff 1 0 = pBusy := by
  unfold loadPower
  rw [Int.mul_one, Int.mul_zero, Int.add_zero, @Int.sub_eq_add_neg pBusy pIdle]
  rw [Int.add_comm pBusy (-pIdle), <- Int.add_assoc pIdle (-pIdle) pBusy, Int.add_right_neg, Int.zero_add]

theorem loadPower_full (pIdle pBusy pOff : Int) : loadPower pIdle pBusy pOff 1 1 = pOff := by
  unfold loadPower
  rw [Int.mul_one, Int.mul_one, @Int.sub_eq_add_neg pBusy pIdle, @Int.sub_eq_add_neg pOff pBusy]
  have h1 : pIdle + (pBusy + -pIdle) = pBusy := by
    rw [Int.add_comm pBusy (-pIdle), <- Int.add_assoc pIdle (-pIdle) pBusy, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.add_comm pOff (-pBusy), <- Int.add_assoc pBusy (-pBusy) pOff, Int.add_right_neg, Int.zero_add]

theorem loadPower_ge_idle {pIdle pBusy pOff u lf : Int}
    (hb : pIdle <= pBusy) (ho : pBusy <= pOff) (hu : 0 <= u) (hl : 0 <= lf) :
    pIdle <= loadPower pIdle pBusy pOff u lf := by
  unfold loadPower
  have h1 : 0 <= (pBusy - pIdle) * u := Int.mul_nonneg (Int.sub_nonneg_of_le hb) hu
  have h2 : 0 <= (pOff - pBusy) * lf := Int.mul_nonneg (Int.sub_nonneg_of_le ho) hl
  have hs := Int.add_le_add_left (Int.add_nonneg h1 h2) pIdle
  rw [Int.add_zero, <- Int.add_assoc pIdle ((pBusy - pIdle) * u) ((pOff - pBusy) * lf)] at hs
  exact hs

theorem loadPower_mono_u {pIdle pBusy pOff u1 u2 lf : Int}
    (hb : pIdle <= pBusy) (hu : u1 <= u2) :
    loadPower pIdle pBusy pOff u1 lf <= loadPower pIdle pBusy pOff u2 lf :=
  Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hu (Int.sub_nonneg_of_le hb)) pIdle)
    ((pOff - pBusy) * lf)

theorem loadPower_mono_lf {pIdle pBusy pOff u l1 l2 : Int}
    (ho : pBusy <= pOff) (hl : l1 <= l2) :
    loadPower pIdle pBusy pOff u l1 <= loadPower pIdle pBusy pOff u l2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hl (Int.sub_nonneg_of_le ho))
    (pIdle + (pBusy - pIdle) * u)

theorem loadPower_mono_idle {p1 p2 c d u lf : Int} (hp : p1 <= p2) (hu : u <= 1) :
    p1 + (c - p1) * u + d * lf <= p2 + (c - p2) * u + d * lf := by
  have h1 : p1 + (c - p1) * u <= p2 + (c - p2) * u := by
    have hdiff : (p2 + (c - p2) * u) - (p1 + (c - p1) * u) = (p2 - p1) * (1 - u) := by
      rw [Int.mul_sub (p2 - p1) 1 u, Int.mul_one]
      rw [Int.sub_mul p2 p1 u, Int.sub_mul c p2 u, Int.sub_mul c p1 u]
      rw [@Int.sub_eq_add_neg (p2 + (c * u - p2 * u)) (p1 + (c * u - p1 * u))]
      rw [@Int.neg_add p1 (c * u - p1 * u), @Int.sub_eq_add_neg (c * u) (p2 * u), @Int.sub_eq_add_neg (c * u) (p1 * u)]
      rw [@Int.neg_add (c * u) (-(p1 * u)), Int.neg_neg]
      rw [<- Int.add_assoc (p2 + (c * u + -(p2 * u))) (-p1) (-(c * u) + p1 * u)]
      rw [Int.add_assoc p2 (c * u + -(p2 * u)) (-p1), Int.add_comm (c * u + -(p2 * u)) (-p1), <- Int.add_assoc p2 (-p1) (c * u + -(p2 * u))]
      rw [Int.add_assoc (p2 + -p1) (c * u + -(p2 * u)) (-(c * u) + p1 * u)]
      rw [Int.add_comm (c * u) (-(p2 * u)), Int.add_assoc (-(p2 * u)) (c * u) (-(c * u) + p1 * u)]
      rw [<- Int.add_assoc (c * u) (-(c * u)) (p1 * u), Int.add_right_neg, Int.zero_add]
      rw [<- @Int.sub_eq_add_neg p2 p1, Int.add_comm (-(p2 * u)) (p1 * u), <- @Int.sub_eq_add_neg (p1 * u) (p2 * u)]
      rw [@Int.sub_eq_add_neg (p2 - p1) (p2 * u - p1 * u), Int.neg_sub (p2 * u) (p1 * u)]
    have hnn : 0 <= (p2 + (c - p2) * u) - (p1 + (c - p1) * u) := by
      rw [hdiff]
      exact Int.mul_nonneg (Int.sub_nonneg_of_le hp) (Int.sub_nonneg_of_le hu)
    exact Int.le_of_sub_nonneg hnn
  exact Int.add_le_add_right h1 (d * lf)

theorem itlScaled_anchor (itlBase b ellWc mKv : Int) :
    itlScaled itlBase b ellWc ellWc mKv = itlBase := by
  unfold itlScaled
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem itlScaled_zero_batch (itlBase ell ellWc mKv : Int) :
    itlScaled itlBase 0 ell ellWc mKv = itlBase := by
  unfold itlScaled
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem itlScaled_zero_kv (itlBase b ell ellWc : Int) :
    itlScaled itlBase b ell ellWc 0 = itlBase := by
  unfold itlScaled
  rw [Int.mul_zero, Int.add_zero]

theorem itlScaled_ge_base {itlBase b ell ellWc mKv : Int}
    (hb : 0 <= b) (hell : ellWc <= ell) (hm : 0 <= mKv) :
    itlBase <= itlScaled itlBase b ell ellWc mKv := by
  unfold itlScaled
  have h := Int.add_le_add_left (Int.mul_nonneg (Int.mul_nonneg hb (Int.sub_nonneg_of_le hell)) hm) itlBase
  rw [Int.add_zero] at h
  exact h

theorem itlScaled_mono_ell {itlBase b l1 l2 ellWc mKv : Int}
    (hb : 0 <= b) (hell : l1 <= l2) (hm : 0 <= mKv) :
    itlScaled itlBase b l1 ellWc mKv <= itlScaled itlBase b l2 ellWc mKv :=
  Int.add_le_add_left
    (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hell ellWc) hb) hm)
    itlBase

theorem itlScaled_mono_batch {itlBase b1 b2 ell ellWc mKv : Int}
    (hb : b1 <= b2) (hell : ellWc <= ell) (hm : 0 <= mKv) :
    itlScaled itlBase b1 ell ellWc mKv <= itlScaled itlBase b2 ell ellWc mKv :=
  Int.add_le_add_left
    (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hb (Int.sub_nonneg_of_le hell)) hm)
    itlBase

theorem itlScaled_mono_base {i1 i2 b ell ellWc mKv : Int} (hi : i1 <= i2) :
    itlScaled i1 b ell ellWc mKv <= itlScaled i2 b ell ellWc mKv :=
  Int.add_le_add_right hi _

theorem loadPower_const_flat (p u lf : Int) : loadPower p p p u lf = p := by
  unfold loadPower
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem itlScaled_shift_base (itlBase delta b ell ellWc mKv : Int) :
    itlScaled (itlBase + delta) b ell ellWc mKv = delta + itlScaled itlBase b ell ellWc mKv := by
  unfold itlScaled
  rw [Int.add_comm itlBase delta, Int.add_assoc delta itlBase _]

theorem loadPower_sample_idle : loadPower 60 280 350 0 0 = 60 := rfl

theorem loadPower_sample_full : loadPower 60 280 350 1 1 = 350 := rfl

theorem itlScaled_sample : itlScaled 12 16 1024 512 2 = 16396 := rfl

theorem itlScaled_sample_anchor : itlScaled 12 16 512 512 2 = 12 := rfl

end GpuInferencePowerLatencyBounds
