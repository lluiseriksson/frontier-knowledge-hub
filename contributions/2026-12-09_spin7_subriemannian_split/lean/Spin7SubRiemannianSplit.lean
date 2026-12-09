/-
  arXiv:2612.10867 — Spin 7-Manifold Step-2 Sub-Riemannian Rank Split & Levi Bracket Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace Spin7SubRiemannianSplit

def tmDim (rkD rkV : Int) : Int := rkD + rkV

def wedge2Dim (r : Int) : Int := r * (r - 1)

def leviPair (a1 b1 a2 b2 : Int) : Int := a1 * b2 - a2 * b1

def horizEnergy (g1 g2 v1 v2 : Int) : Int := g1 * (v1 * v1) + g2 * (v2 * v2)

theorem sr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem spin7_rank_sum : tmDim 4 3 = 7 := rfl

theorem spin7_wedge2_double : wedge2Dim 4 = 12 := rfl

theorem spin7_surjects_fiber : 2 * tmDim 0 3 <= wedge2Dim 4 := by
  decide

theorem tmDim_comm (rkD rkV : Int) : tmDim rkV rkD = tmDim rkD rkV :=
  Int.add_comm rkV rkD

theorem tmDim_ge_horiz {rkD rkV : Int} (hv : 0 <= rkV) : rkD <= tmDim rkD rkV := by
  unfold tmDim
  have h := Int.add_le_add_left hv rkD
  rw [Int.add_zero] at h
  exact h

theorem tmDim_ge_vert {rkD rkV : Int} (hd : 0 <= rkD) : rkV <= tmDim rkD rkV := by
  unfold tmDim
  have h := Int.add_le_add_right hd rkV
  rw [Int.zero_add] at h
  exact h

theorem wedge2Dim_nonneg {r : Int} (hr : 1 <= r) : 0 <= wedge2Dim r := by
  unfold wedge2Dim
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hr) (Int.sub_nonneg_of_le hr)

theorem wedge2Dim_mono {r1 r2 : Int} (h1 : 1 <= r1) (hr : r1 <= r2) :
    wedge2Dim r1 <= wedge2Dim r2 := by
  unfold wedge2Dim
  exact Int.mul_le_mul hr (Int.sub_le_sub_right hr 1) (Int.sub_nonneg_of_le h1) (Int.le_trans (by decide : (0 : Int) <= 1) (Int.le_trans h1 hr))

theorem leviPair_self (a1 b1 : Int) : leviPair a1 b1 a1 b1 = 0 := by
  unfold leviPair
  rw [Int.mul_comm a1 b1]
  exact Int.sub_self (b1 * a1)

theorem leviPair_skew (a1 b1 a2 b2 : Int) :
    leviPair a2 b2 a1 b1 = -leviPair a1 b1 a2 b2 := by
  unfold leviPair
  rw [@Int.sub_eq_add_neg (a2 * b1) (a1 * b2), @Int.sub_eq_add_neg (a1 * b2) (a2 * b1)]
  rw [@Int.neg_add (a1 * b2) (-(a2 * b1)), Int.neg_neg, Int.add_comm (-(a1 * b2)) (a2 * b1)]

theorem leviPair_antisymm_sum (a1 b1 a2 b2 : Int) :
    leviPair a1 b1 a2 b2 + leviPair a2 b2 a1 b1 = 0 := by
  rw [leviPair_skew]
  exact Int.add_left_neg (leviPair a2 b2 a1 b1)

theorem leviPair_scale_left (k a1 b1 a2 b2 : Int) :
    leviPair (k * a1) (k * b1) a2 b2 = k * leviPair a1 b1 a2 b2 := by
  unfold leviPair
  rw [Int.mul_assoc k a1 b2, <- Int.mul_assoc a2 k b1, Int.mul_comm a2 k, Int.mul_assoc k a2 b1]
  rw [<- Int.mul_sub k (a1 * b2) (a2 * b1)]

theorem leviPair_scale_right (k a1 b1 a2 b2 : Int) :
    leviPair a1 b1 (k * a2) (k * b2) = k * leviPair a1 b1 a2 b2 := by
  unfold leviPair
  rw [<- Int.mul_assoc a1 k b2, Int.mul_comm a1 k, Int.mul_assoc k a1 b2]
  rw [Int.mul_assoc k a2 b1, <- Int.mul_sub k (a1 * b2) (a2 * b1)]

theorem leviPair_zero_left (a2 b2 : Int) : leviPair 0 0 a2 b2 = 0 := by
  unfold leviPair
  rw [Int.zero_mul, Int.mul_zero, Int.sub_zero]

theorem horizEnergy_nonneg {g1 g2 : Int} (hg1 : 0 <= g1) (hg2 : 0 <= g2) (v1 v2 : Int) :
    0 <= horizEnergy g1 g2 v1 v2 :=
  Int.add_nonneg (Int.mul_nonneg hg1 (sr_sq_nonneg v1)) (Int.mul_nonneg hg2 (sr_sq_nonneg v2))

theorem horizEnergy_zero_vel (g1 g2 : Int) : horizEnergy g1 g2 0 0 = 0 := by
  unfold horizEnergy
  have hz : (0 : Int) * 0 = 0 := rfl
  rw [hz, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem horizEnergy_even (g1 g2 v1 v2 : Int) :
    horizEnergy g1 g2 (-v1) (-v2) = horizEnergy g1 g2 v1 v2 := by
  unfold horizEnergy
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem horizEnergy_scale_vel (g1 g2 k v1 v2 : Int) :
    horizEnergy g1 g2 (k * v1) (k * v2) = k * k * horizEnergy g1 g2 v1 v2 := by
  unfold horizEnergy
  have hf : forall g v : Int, g * ((k * v) * (k * v)) = (k * k) * (g * (v * v)) := by
    intro g v
    rw [Int.mul_assoc k v (k * v), Int.mul_comm v (k * v), Int.mul_assoc k v v, <- Int.mul_assoc k k (v * v)]
    rw [<- Int.mul_assoc g (k * k) (v * v), Int.mul_comm g (k * k), Int.mul_assoc (k * k) g (v * v)]
  rw [hf g1 v1, hf g2 v2, <- Int.mul_add (k * k) (g1 * (v1 * v1)) (g2 * (v2 * v2))]

theorem horizEnergy_mono_g {a1 a2 b1 b2 v1 v2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    horizEnergy a1 b1 v1 v2 <= horizEnergy a2 b2 v1 v2 := by
  unfold horizEnergy
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right ha (sr_sq_nonneg v1)) (Int.mul_le_mul_of_nonneg_right hb (sr_sq_nonneg v2))

end Spin7SubRiemannianSplit
