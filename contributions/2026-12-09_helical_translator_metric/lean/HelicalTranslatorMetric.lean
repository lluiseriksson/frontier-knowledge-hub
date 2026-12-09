/-
  arXiv:2612.10807 — Periodic Translating Soliton Helical Metric Determinant Identity
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HelicalTranslatorMetric

def metricG11 (rSq thR : Int) : Int := 1 + rSq * (thR * thR)

def metricG22 (rSq thZ : Int) : Int := 1 + rSq * (thZ * thZ)

def metricG12 (rSq thR thZ : Int) : Int := rSq * (thR * thZ)

def metricDet (rSq thR thZ : Int) : Int :=
  metricG11 rSq thR * metricG22 rSq thZ - metricG12 rSq thR thZ * metricG12 rSq thR thZ

theorem ht_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem metricG11_ge_one {rSq : Int} (hr : 0 <= rSq) (thR : Int) : 1 <= metricG11 rSq thR := by
  unfold metricG11
  have h := Int.add_le_add_left (Int.mul_nonneg hr (ht_sq_nonneg thR)) 1
  rw [Int.add_zero] at h
  exact h

theorem metricG22_ge_one {rSq : Int} (hr : 0 <= rSq) (thZ : Int) : 1 <= metricG22 rSq thZ := by
  unfold metricG22
  have h := Int.add_le_add_left (Int.mul_nonneg hr (ht_sq_nonneg thZ)) 1
  rw [Int.add_zero] at h
  exact h

theorem metricG11_zero_r (thR : Int) : metricG11 0 thR = 1 := by
  unfold metricG11
  rw [Int.zero_mul, Int.add_zero]

theorem metricG22_zero_r (thZ : Int) : metricG22 0 thZ = 1 := by
  unfold metricG22
  rw [Int.zero_mul, Int.add_zero]

theorem metricG12_zero_r (thR thZ : Int) : metricG12 0 thR thZ = 0 := by
  unfold metricG12
  rw [Int.zero_mul]

theorem metricG12_symm (rSq thR thZ : Int) : metricG12 rSq thR thZ = metricG12 rSq thZ thR := by
  unfold metricG12
  rw [Int.mul_comm thR thZ]

theorem metricDet_exact (rSq thR thZ : Int) :
    metricDet rSq thR thZ = 1 + rSq * (thR * thR + thZ * thZ) := by
  unfold metricDet metricG11 metricG22 metricG12
  have hL : (1 + rSq * (thR * thR)) * (1 + rSq * (thZ * thZ)) =
      1 + rSq * (thR * thR + thZ * thZ) + (rSq * (thR * thR)) * (rSq * (thZ * thZ)) := by
    rw [Int.add_mul 1 (rSq * (thR * thR)) (1 + rSq * (thZ * thZ)), Int.one_mul]
    rw [Int.mul_add (rSq * (thR * thR)) 1 (rSq * (thZ * thZ)), Int.mul_one]
    rw [<- Int.add_assoc (1 + rSq * (thZ * thZ)) (rSq * (thR * thR)) ((rSq * (thR * thR)) * (rSq * (thZ * thZ)))]
    rw [Int.add_assoc 1 (rSq * (thZ * thZ)) (rSq * (thR * thR))]
    rw [Int.add_comm (rSq * (thZ * thZ)) (rSq * (thR * thR)), <- Int.mul_add rSq (thR * thR) (thZ * thZ)]
  have hC : (rSq * (thR * thR)) * (rSq * (thZ * thZ)) = (rSq * (thR * thZ)) * (rSq * (thR * thZ)) := by
    have hp : forall u v : Int, (rSq * u) * (rSq * v) = (rSq * rSq) * (u * v) := by
      intro u v
      rw [Int.mul_assoc rSq u (rSq * v), Int.mul_comm u (rSq * v), Int.mul_assoc rSq v u, Int.mul_comm v u]
      rw [<- Int.mul_assoc rSq rSq (u * v)]
    have h4 : (thR * thR) * (thZ * thZ) = (thR * thZ) * (thR * thZ) := by
      rw [Int.mul_assoc thR thR (thZ * thZ), Int.mul_comm thR (thZ * thZ), Int.mul_assoc thZ thZ thR]
      rw [Int.mul_comm thZ thR, <- Int.mul_assoc thR thZ (thR * thZ)]
    rw [hp (thR * thR) (thZ * thZ), hp (thR * thZ) (thR * thZ), h4]
  rw [hL, hC, Int.add_sub_cancel]

theorem metricDet_ge_one {rSq : Int} (hr : 0 <= rSq) (thR thZ : Int) :
    1 <= metricDet rSq thR thZ := by
  rw [metricDet_exact]
  have h := Int.add_le_add_left (Int.mul_nonneg hr (Int.add_nonneg (ht_sq_nonneg thR) (ht_sq_nonneg thZ))) 1
  rw [Int.add_zero] at h
  exact h

theorem metricDet_pos {rSq : Int} (hr : 0 <= rSq) (thR thZ : Int) : 0 < metricDet rSq thR thZ :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (metricDet_ge_one hr thR thZ)

theorem metricDet_zero_r (thR thZ : Int) : metricDet 0 thR thZ = 1 := by
  rw [metricDet_exact, Int.zero_mul, Int.add_zero]

theorem metricDet_swap_derivs (rSq thR thZ : Int) : metricDet rSq thR thZ = metricDet rSq thZ thR := by
  rw [metricDet_exact, metricDet_exact, Int.add_comm (thR * thR) (thZ * thZ)]

theorem metricDet_even_derivs (rSq thR thZ : Int) :
    metricDet rSq (-thR) (-thZ) = metricDet rSq thR thZ := by
  rw [metricDet_exact, metricDet_exact, Int.neg_mul_neg, Int.neg_mul_neg]

theorem metricDet_mono_r {r1 r2 thR thZ : Int} (hr : r1 <= r2) :
    metricDet r1 thR thZ <= metricDet r2 thR thZ := by
  rw [metricDet_exact, metricDet_exact]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hr (Int.add_nonneg (ht_sq_nonneg thR) (ht_sq_nonneg thZ))) 1

theorem gram_cs_ineq {rSq : Int} (hr : 0 <= rSq) (thR thZ : Int) :
    metricG12 rSq thR thZ * metricG12 rSq thR thZ <= metricG11 rSq thR * metricG22 rSq thZ := by
  apply Int.le_of_sub_nonneg
  change 0 <= metricDet rSq thR thZ
  exact Int.le_trans (by decide : (0 : Int) <= 1) (metricDet_ge_one hr thR thZ)

theorem metricG11_mono_r {r1 r2 thR : Int} (hr : r1 <= r2) :
    metricG11 r1 thR <= metricG11 r2 thR :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hr (ht_sq_nonneg thR)) 1

theorem metricG22_mono_r {r1 r2 thZ : Int} (hr : r1 <= r2) :
    metricG22 r1 thZ <= metricG22 r2 thZ :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hr (ht_sq_nonneg thZ)) 1

theorem metricDet_ge_metricG11 {rSq : Int} (hr : 0 <= rSq) (thR thZ : Int) :
    metricG11 rSq thR <= metricDet rSq thR thZ := by
  rw [metricDet_exact]
  unfold metricG11
  rw [Int.mul_add rSq (thR * thR) (thZ * thZ), <- Int.add_assoc 1 (rSq * (thR * thR)) (rSq * (thZ * thZ))]
  have h := Int.add_le_add_left (Int.mul_nonneg hr (ht_sq_nonneg thZ)) (1 + rSq * (thR * thR))
  rw [Int.add_zero] at h
  exact h

theorem metricDet_ge_metricG22 {rSq : Int} (hr : 0 <= rSq) (thR thZ : Int) :
    metricG22 rSq thZ <= metricDet rSq thR thZ := by
  rw [metricDet_swap_derivs]
  exact metricDet_ge_metricG11 hr thZ thR

theorem frame_ortho_norm_one (c s : Int) (h : c * c + s * s = 1) : c * c <= 1 := by
  rw [<- h]
  have hb := Int.add_le_add_left (ht_sq_nonneg s) (c * c)
  rw [Int.add_zero] at hb
  exact hb

end HelicalTranslatorMetric
