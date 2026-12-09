/-
  arXiv:2612.10923 — Primordial Magma Ocean CBL Flux, Kinetic Energy & Radiative Quartic Identities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MagmaOceanFluxKinetic

def cblFluxScaled (k tM tS : Int) : Int := k * (tM - tS)

def layerKeScaled (u v dp : Int) : Int := (u * u + v * v) * dp

def radQuartic (tS tB : Int) : Int :=
  tS * tS * tS * tS - tB * tB * tB * tB

theorem mo_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem cblFluxScaled_nonneg {k tM tS : Int} (hk : 0 <= k) (ht : tS <= tM) :
    0 <= cblFluxScaled k tM tS :=
  Int.mul_nonneg hk (Int.sub_nonneg_of_le ht)

theorem cblFluxScaled_pos {k tM tS : Int} (hk : 0 < k) (ht : tS < tM) :
    0 < cblFluxScaled k tM tS :=
  Int.mul_pos hk (Int.sub_pos.mpr ht)

theorem cblFluxScaled_eq_temp (k t : Int) : cblFluxScaled k t t = 0 := by
  unfold cblFluxScaled
  rw [Int.sub_self, Int.mul_zero]

theorem cblFluxScaled_zero_k (tM tS : Int) : cblFluxScaled 0 tM tS = 0 := by
  unfold cblFluxScaled
  rw [Int.zero_mul]

theorem cblFluxScaled_feedback (k tM tS dTs : Int) :
    cblFluxScaled k tM (tS + dTs) - cblFluxScaled k tM tS = -(k * dTs) := by
  unfold cblFluxScaled
  rw [<- Int.mul_sub k (tM - (tS + dTs)) (tM - tS)]
  have hd : (tM - (tS + dTs)) - (tM - tS) = -dTs := by
    rw [@Int.sub_eq_add_neg tM (tS + dTs), @Int.neg_add tS dTs, @Int.sub_eq_add_neg tM tS]
    rw [@Int.sub_eq_add_neg (tM + (-tS + -dTs)) (tM + -tS), @Int.neg_add tM (-tS), Int.neg_neg]
    rw [Int.add_assoc tM (-tS + -dTs) (-tM + tS), Int.add_comm (-tS + -dTs) (-tM + tS)]
    rw [Int.add_assoc (-tM) tS (-tS + -dTs), Int.add_comm (-tM) (tS + (-tS + -dTs))]
    rw [<- Int.add_assoc tS (-tS) (-dTs), Int.add_right_neg, Int.zero_add]
    rw [<- Int.add_assoc tM (-dTs) (-tM), Int.add_comm tM (-dTs)]
    rw [Int.add_assoc (-dTs) tM (-tM), Int.add_right_neg, Int.add_zero]
  rw [hd, Int.mul_neg]

theorem cblFluxScaled_shift (k tM tS s : Int) :
    cblFluxScaled k (tM + s) (tS + s) = cblFluxScaled k tM tS := by
  unfold cblFluxScaled
  have hd : (tM + s) - (tS + s) = tM - tS := by
    rw [@Int.sub_eq_add_neg (tM + s) (tS + s), @Int.neg_add tS s]
    rw [Int.add_assoc tM s (-tS + -s), Int.add_comm s (-tS + -s)]
    rw [Int.add_assoc (-tS) (-s) s, Int.add_left_neg, Int.add_zero, <- @Int.sub_eq_add_neg tM tS]
  rw [hd]

theorem cblFluxScaled_mono_tM {k t1 t2 tS : Int} (hk : 0 <= k) (ht : t1 <= t2) :
    cblFluxScaled k t1 tS <= cblFluxScaled k t2 tS :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right ht tS) hk

theorem cblFluxScaled_anti_tS {k tM s1 s2 : Int} (hk : 0 <= k) (hs : s1 <= s2) :
    cblFluxScaled k tM s2 <= cblFluxScaled k tM s1 := by
  unfold cblFluxScaled
  rw [@Int.sub_eq_add_neg tM s2, @Int.sub_eq_add_neg tM s1]
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left (Int.neg_le_neg hs) tM) hk

theorem layerKeScaled_nonneg {u v dp : Int} (hdp : 0 <= dp) :
    0 <= layerKeScaled u v dp :=
  Int.mul_nonneg (Int.add_nonneg (mo_sq_nonneg u) (mo_sq_nonneg v)) hdp

theorem layerKeScaled_zero_dp (u v : Int) : layerKeScaled u v 0 = 0 := by
  unfold layerKeScaled
  rw [Int.mul_zero]

theorem layerKeScaled_zero_vel (dp : Int) : layerKeScaled 0 0 dp = 0 := by
  unfold layerKeScaled
  rw [Int.mul_zero, Int.add_zero, Int.zero_mul]

theorem layerKeScaled_even (u v dp : Int) :
    layerKeScaled (-u) (-v) dp = layerKeScaled u v dp := by
  unfold layerKeScaled
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem layerKeScaled_symm_uv (u v dp : Int) :
    layerKeScaled v u dp = layerKeScaled u v dp := by
  unfold layerKeScaled
  rw [Int.add_comm (v * v) (u * u)]

theorem layerKeScaled_scale_vel (c u v dp : Int) :
    layerKeScaled (c * u) (c * v) dp = c * c * layerKeScaled u v dp := by
  unfold layerKeScaled
  have hf : forall x : Int, (c * x) * (c * x) = (c * c) * (x * x) := by
    intro x
    rw [Int.mul_assoc c x (c * x), Int.mul_comm x (c * x), Int.mul_assoc c x x, <- Int.mul_assoc c c (x * x)]
  rw [hf u, hf v, <- Int.mul_add (c * c) (u * u) (v * v), Int.mul_assoc (c * c) (u * u + v * v) dp]

theorem radQuartic_factor (tS tB : Int) :
    radQuartic tS tB = (tS - tB) * (tS + tB) * (tS * tS + tB * tB) := by
  unfold radQuartic
  have hd2 : (tS - tB) * (tS + tB) = tS * tS - tB * tB := by
    rw [Int.sub_mul tS tB (tS + tB), Int.mul_add tS tS tB, Int.mul_add tB tS tB, Int.mul_comm tB tS]
    rw [@Int.sub_eq_add_neg (tS * tS + tS * tB) (tS * tB + tB * tB), @Int.neg_add (tS * tB) (tB * tB)]
    rw [Int.add_assoc (tS * tS) (tS * tB) (-(tS * tB) + -(tB * tB))]
    rw [<- Int.add_assoc (tS * tB) (-(tS * tB)) (-(tB * tB)), Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg (tS * tS) (tB * tB)]
  rw [hd2]
  rw [Int.sub_mul (tS * tS) (tB * tB) (tS * tS + tB * tB)]
  rw [Int.mul_add (tS * tS) (tS * tS) (tB * tB), Int.mul_add (tB * tB) (tS * tS) (tB * tB)]
  rw [Int.mul_comm (tB * tB) (tS * tS)]
  rw [@Int.sub_eq_add_neg (tS * tS * (tS * tS) + tS * tS * (tB * tB)) (tS * tS * (tB * tB) + tB * tB * (tB * tB))]
  rw [@Int.neg_add (tS * tS * (tB * tB)) (tB * tB * (tB * tB))]
  rw [Int.add_assoc (tS * tS * (tS * tS)) (tS * tS * (tB * tB)) (-(tS * tS * (tB * tB)) + -(tB * tB * (tB * tB)))]
  rw [<- Int.add_assoc (tS * tS * (tB * tB)) (-(tS * tS * (tB * tB))) (-(tB * tB * (tB * tB)))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (tS * tS * (tS * tS)) (tB * tB * (tB * tB))]
  rw [Int.mul_assoc (tS * tS) tS tS, Int.mul_assoc (tB * tB) tB tB]

theorem radQuartic_nonneg {tS tB : Int} (h0 : 0 <= tB) (ht : tB <= tS) :
    0 <= radQuartic tS tB := by
  rw [radQuartic_factor]
  have hs0 : 0 <= tS := Int.le_trans h0 ht
  exact Int.mul_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le ht) (Int.add_nonneg hs0 h0)) (Int.add_nonneg (mo_sq_nonneg tS) (mo_sq_nonneg tB))

theorem radQuartic_zero_eq (t : Int) : radQuartic t t = 0 := by
  unfold radQuartic
  exact Int.sub_self (t * t * t * t)

theorem radQuartic_antisymm (tS tB : Int) : radQuartic tB tS = -radQuartic tS tB := by
  unfold radQuartic
  rw [@Int.sub_eq_add_neg (tB * tB * tB * tB) (tS * tS * tS * tS)]
  rw [@Int.sub_eq_add_neg (tS * tS * tS * tS) (tB * tB * tB * tB)]
  rw [@Int.neg_add (tS * tS * tS * tS) (-(tB * tB * tB * tB)), Int.neg_neg]
  rw [Int.add_comm (-(tS * tS * tS * tS)) (tB * tB * tB * tB)]

theorem radQuartic_even (tS tB : Int) : radQuartic (-tS) (-tB) = radQuartic tS tB := by
  unfold radQuartic
  rw [Int.neg_mul_neg, Int.mul_assoc (tS * tS) (-tS) (-tS), Int.neg_mul_neg]
  rw [<- Int.mul_assoc (tS * tS) tS tS]
  rw [Int.neg_mul_neg, Int.mul_assoc (tB * tB) (-tB) (-tB), Int.neg_mul_neg]
  rw [<- Int.mul_assoc (tB * tB) tB tB]

end MagmaOceanFluxKinetic
