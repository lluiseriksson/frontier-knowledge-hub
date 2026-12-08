/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11502
  Gong — AdamW Momentum Correction via Feed-Forward Output Displacements
  (20 theorems, Init-only).
-/

namespace AdamwTangentDisplacementObjective

def momMix (gk m tgt : Int) : Int := (1 - gk) * m + gk * tgt

def ffnFinite (wd dwD wu dwU x : Int) : Int := (wd + dwD) * ((wu + dwU) * x) - wd * (wu * x)

def ffnTan (wd dwD wu dwU x : Int) : Int := dwD * (wu * x) + wd * (dwU * x)

def dispObj2 (res mu md kap : Int) : Int := res * res + kap * (mu * mu + md * md)

theorem aw_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem momMix_zero_gk (m tgt : Int) : momMix 0 m tgt = m := by
  unfold momMix
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem momMix_one_gk (m tgt : Int) : momMix 1 m tgt = tgt := by
  unfold momMix
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem momMix_fixed (gk m : Int) : momMix gk m m = m := by
  unfold momMix
  rw [<- Int.add_mul (1 - gk) gk m, @Int.sub_eq_add_neg 1 gk, Int.add_assoc 1 (-gk) gk, Int.add_left_neg, Int.add_zero, Int.one_mul]

theorem momMix_lower {gk m tgt : Int} (h0 : 0 <= gk) (h1 : gk <= 1) (hm : m <= tgt) :
    m <= momMix gk m tgt := by
  unfold momMix
  have hle : gk * m <= gk * tgt := Int.mul_le_mul_of_nonneg_left hm h0
  have ha := Int.add_le_add_left hle ((1 - gk) * m)
  rw [<- Int.add_mul (1 - gk) gk m, @Int.sub_eq_add_neg 1 gk, Int.add_assoc 1 (-gk) gk, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h1
  exact ha

theorem momMix_upper {gk m tgt : Int} (h0 : 0 <= gk) (h1 : gk <= 1) (hm : m <= tgt) :
    momMix gk m tgt <= tgt := by
  unfold momMix
  have hnn : 0 <= 1 - gk := Int.sub_nonneg_of_le h1
  have hle : (1 - gk) * m <= (1 - gk) * tgt := Int.mul_le_mul_of_nonneg_left hm hnn
  have ha := Int.add_le_add_right hle (gk * tgt)
  rw [<- Int.add_mul (1 - gk) gk tgt, @Int.sub_eq_add_neg 1 gk, Int.add_assoc 1 (-gk) gk, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h0
  exact ha

theorem ffnFinite_zero_steps (wd wu x : Int) : ffnFinite wd 0 wu 0 x = 0 := by
  unfold ffnFinite
  rw [Int.add_zero, Int.add_zero, Int.sub_self]

theorem ffnTan_zero_steps (wd wu x : Int) : ffnTan wd 0 wu 0 x = 0 := by
  unfold ffnTan
  rw [Int.zero_mul, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem ffnFinite_zero_x (wd dwD wu dwU : Int) : ffnFinite wd dwD wu dwU 0 = 0 := by
  unfold ffnFinite
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem ffnTan_zero_x (wd dwD wu dwU : Int) : ffnTan wd dwD wu dwU 0 = 0 := by
  unfold ffnTan
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem ffn_finite_minus_tan (wd dwD wu dwU x : Int) :
    ffnFinite wd dwD wu dwU x - ffnTan wd dwD wu dwU x = dwD * (dwU * x) := by
  unfold ffnFinite ffnTan
  rw [Int.add_mul wd dwD ((wu + dwU) * x), Int.add_mul wu dwU x]
  rw [@Int.mul_add wd (wu * x) (dwU * x), @Int.mul_add dwD (wu * x) (dwU * x)]
  rw [Int.add_assoc (wd * (wu * x)) (wd * (dwU * x)) _, Int.add_comm (wd * (wu * x)) _]
  rw [Int.add_sub_cancel]
  rw [<- Int.add_assoc (wd * (dwU * x)) (dwD * (wu * x)) (dwD * (dwU * x))]
  rw [Int.add_comm (wd * (dwU * x)) (dwD * (wu * x))]
  rw [Int.add_comm (dwD * (wu * x) + wd * (dwU * x)) (dwD * (dwU * x)), Int.add_sub_cancel]

theorem ffnFinite_eq_tan_at_zero_u (wd dwD wu x : Int) :
    ffnFinite wd dwD wu 0 x = ffnTan wd dwD wu 0 x := by
  have h := ffn_finite_minus_tan wd dwD wu 0 x
  rw [Int.zero_mul, Int.mul_zero] at h
  have ha := congrArg (fun z => z + ffnTan wd dwD wu 0 x) h
  rw [Int.sub_add_cancel, Int.zero_add] at ha
  exact ha

theorem dispObj2_nonneg {kap : Int} (hk : 0 <= kap) (res mu md : Int) :
    0 <= dispObj2 res mu md kap :=
  Int.add_nonneg (aw_sq_nonneg res) (Int.mul_nonneg hk (Int.add_nonneg (aw_sq_nonneg mu) (aw_sq_nonneg md)))

theorem dispObj2_zero_all (kap : Int) : dispObj2 0 0 0 kap = 0 := by
  unfold dispObj2
  rw [Int.mul_zero, Int.add_zero, Int.mul_zero, Int.add_zero]

theorem dispObj2_mono_kap {res mu md k1 k2 : Int} (hk : k1 <= k2) :
    dispObj2 res mu md k1 <= dispObj2 res mu md k2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hk (Int.add_nonneg (aw_sq_nonneg mu) (aw_sq_nonneg md))) (res * res)

theorem dispObj2_mono_res {r1 r2 mu md kap : Int} (h0 : 0 <= r1) (h : r1 <= r2) :
    dispObj2 r1 mu md kap <= dispObj2 r2 mu md kap :=
  Int.add_le_add_right
    (Int.le_trans (Int.mul_le_mul_of_nonneg_left h h0) (Int.mul_le_mul_of_nonneg_right h (Int.le_trans h0 h))) _

theorem dispObj2_symm_m (res mu md kap : Int) :
    dispObj2 res mu md kap = dispObj2 res md mu kap := by
  unfold dispObj2
  rw [Int.add_comm (mu * mu) (md * md)]

theorem momMix_sample : momMix 1 4 7 = 7 := rfl

theorem ffnFinite_sample : ffnFinite 2 1 3 1 2 = 12 := rfl

theorem dispObj2_sample : dispObj2 3 2 1 4 = 29 := rfl

end AdamwTangentDisplacementObjective
