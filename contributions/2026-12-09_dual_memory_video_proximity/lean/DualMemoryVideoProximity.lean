/-
  DualMemoryVideoProximity (arXiv:2612.10379)
  Zero-dependency Init-only exact integer formalization of dual-level
  video proximity reward, boundary distance bounds, redundancy scaling,
  and convex reward interpolation.
-/

namespace DualMemoryVideoProximity

def rProxNum (lamNum qDen psiNum qNum psiDen : Int) : Int :=
  lamNum * psiNum * qDen + (100 - lamNum) * qNum * psiDen

def boundaryDistNonnegSum (d1 d2 : Int) : Int := d1 + d2

theorem r_prox_lam_zero (qDen psiNum qNum psiDen : Int) :
    rProxNum 0 qDen psiNum qNum psiDen = 100 * qNum * psiDen := by
  dsimp [rProxNum]
  rw [Int.zero_mul, Int.zero_mul, Int.zero_add]

theorem r_prox_lam_full (qDen psiNum qNum psiDen : Int) :
    rProxNum 100 qDen psiNum qNum psiDen = 100 * psiNum * qDen := by
  dsimp [rProxNum]
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem r_prox_equal_branches (lamNum v : Int) :
    lamNum * v + (100 - lamNum) * v = 100 * v := by
  rw [← Int.add_mul]
  have h1 : lamNum + (100 - lamNum) = 100 := by
    rw [Int.sub_eq_add_neg, Int.add_left_comm, Int.add_right_neg, Int.add_zero]
  rw [h1]

theorem r_prox_lower_bound (lamNum qDen psiNum qNum psiDen : Int)
    (hl1 : 0 <= lamNum) (hl2 : lamNum <= 100)
    (hqd : 0 <= qDen) (hpsid : 0 <= psiDen)
    (hle : qNum * psiDen <= psiNum * qDen) :
    100 * (qNum * psiDen) <= rProxNum lamNum qDen psiNum qNum psiDen := by
  dsimp [rProxNum]
  have h0 : 0 <= 100 - lamNum := Int.sub_nonneg.mpr hl2
  have hterm : lamNum * (qNum * psiDen) <= lamNum * (psiNum * qDen) :=
    Int.mul_le_mul_of_nonneg_left hle hl1
  have hsum : lamNum * (qNum * psiDen) + (100 - lamNum) * (qNum * psiDen) <=
      lamNum * (psiNum * qDen) + (100 - lamNum) * (qNum * psiDen) :=
    Int.add_le_add_right hterm _
  have hleft : lamNum * (qNum * psiDen) + (100 - lamNum) * (qNum * psiDen) =
      100 * (qNum * psiDen) :=
    r_prox_equal_branches lamNum (qNum * psiDen)
  rw [hleft] at hsum
  have _ := h0
  have _ := hqd
  have _ := hpsid
  rw [Int.mul_assoc, Int.mul_assoc]
  exact hsum

theorem r_prox_upper_bound (lamNum qDen psiNum qNum psiDen : Int)
    (hl1 : 0 <= lamNum) (hl2 : lamNum <= 100)
    (hle : qNum * psiDen <= psiNum * qDen) :
    rProxNum lamNum qDen psiNum qNum psiDen <= 100 * (psiNum * qDen) := by
  dsimp [rProxNum]
  have h0 : 0 <= 100 - lamNum := Int.sub_nonneg.mpr hl2
  have hterm : (100 - lamNum) * (qNum * psiDen) <= (100 - lamNum) * (psiNum * qDen) :=
    Int.mul_le_mul_of_nonneg_left hle h0
  have hsum : lamNum * (psiNum * qDen) + (100 - lamNum) * (qNum * psiDen) <=
      lamNum * (psiNum * qDen) + (100 - lamNum) * (psiNum * qDen) :=
    Int.add_le_add_left hterm _
  have hright : lamNum * (psiNum * qDen) + (100 - lamNum) * (psiNum * qDen) =
      100 * (psiNum * qDen) :=
    r_prox_equal_branches lamNum (psiNum * qDen)
  rw [hright] at hsum
  have _ := hl1
  rw [Int.mul_assoc, Int.mul_assoc]
  exact hsum

theorem boundary_dist_nonneg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= boundaryDistNonnegSum d1 d2 :=
  Int.add_nonneg h1 h2

theorem boundary_dist_zero_iff (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2)
    (hz : boundaryDistNonnegSum d1 d2 = 0) : d1 = 0 ∧ d2 = 0 := by
  dsimp [boundaryDistNonnegSum] at hz
  have hd1_le : d1 <= 0 := by
    have hle : d1 + 0 <= d1 + d2 := Int.add_le_add_left h2 d1
    rw [Int.add_zero, hz] at hle
    exact hle
  have hd1 : d1 = 0 := Int.le_antisymm hd1_le h1
  rw [hd1, Int.zero_add] at hz
  exact And.intro hd1 hz

theorem clamped_rho_nonneg (dist dNorm : Int) (h1 : 0 <= dist) (h2 : 0 <= dNorm) :
    0 <= min dNorm dist :=
  Int.le_min.mpr (And.intro h2 h1)

theorem clamped_rho_le_norm (dist dNorm : Int) :
    min dNorm dist <= dNorm :=
  Int.min_le_left dNorm dist

theorem complement_rho_nonneg (dist dNorm : Int) :
    0 <= dNorm - min dNorm dist :=
  Int.sub_nonneg.mpr (Int.min_le_left dNorm dist)

theorem complement_rho_le_norm (dist dNorm : Int) (h1 : 0 <= dist) (h2 : 0 <= dNorm) :
    dNorm - min dNorm dist <= dNorm := by
  have hm : 0 <= min dNorm dist := clamped_rho_nonneg dist dNorm h1 h2
  have hs : dNorm - min dNorm dist <= dNorm - 0 :=
    Int.sub_le_sub_left hm dNorm
  rw [Int.sub_zero] at hs
  exact hs

theorem squared_margin_monotone (a b : Int) (ha : 0 <= a) (hab : a <= b) :
    a * a <= b * b := by
  have hb : 0 <= b := Int.le_trans ha hab
  exact Int.mul_le_mul hab hab ha hb

theorem cubed_margin_monotone (a b : Int) (ha : 0 <= a) (hab : a <= b) :
    a * a * a <= b * b * b := by
  have hb : 0 <= b := Int.le_trans ha hab
  have h2 : a * a <= b * b := Int.mul_le_mul hab hab ha hb
  have hb2 : 0 <= b * b := Int.mul_nonneg hb hb
  exact Int.mul_le_mul h2 hab ha hb2

theorem recall_cap_nonneg (lStar eLen : Int) (hl : 0 <= lStar) (he : 0 <= eLen) :
    0 <= min eLen lStar :=
  Int.le_min.mpr (And.intro he hl)

theorem recall_cap_le_len (lStar eLen : Int) :
    min eLen lStar <= eLen :=
  Int.min_le_left eLen lStar

theorem recall_product_nonneg (capLen lStar : Int) (hc : 0 <= capLen) (hl : 0 <= lStar) :
    0 <= capLen * lStar :=
  Int.mul_nonneg hc hl

theorem chi_clamp_lower (raw lStar chiMax : Int)
    (h1 : lStar <= chiMax) (h2 : lStar <= max lStar raw) :
    lStar <= min chiMax (max lStar raw) :=
  Int.le_min.mpr (And.intro h1 h2)

theorem chi_clamp_upper (raw lStar chiMax : Int) :
    min chiMax (max lStar raw) <= chiMax :=
  Int.min_le_left chiMax (max lStar raw)

theorem norm_factor_ge_first (gs tr : Int) :
    gs <= max gs tr :=
  Int.le_max_left gs tr

theorem r_prox_convex_shift (qDen psiNum qNum psiDen : Int)
    (hle : qNum * psiDen <= psiNum * qDen) :
    rProxNum 0 qDen psiNum qNum psiDen <= rProxNum 100 qDen psiNum qNum psiDen := by
  rw [r_prox_lam_zero, r_prox_lam_full, Int.mul_assoc, Int.mul_assoc]
  exact Int.mul_le_mul_of_nonneg_left hle (by decide)

end DualMemoryVideoProximity
