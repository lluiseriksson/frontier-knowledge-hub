/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11598
  Berasi et al. — EgoIDK: Benchmarking Abstention under Missing Visual Evidence
  (20 theorems, Init-only).
-/

namespace EgoidkAbstentionHarmonicBounds

def youdenDelta (abstU abstA : Int) : Int := abstU - abstA

def covRate (scale abstA : Int) : Int := scale - abstA

def hmProd (accA abstU : Int) : Int := 2 * accA * abstU

def amGapNum (accA abstU : Int) : Int := (accA + abstU) * (accA + abstU) - 4 * accA * abstU

theorem ego_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem youdenDelta_const_policy (p : Int) : youdenDelta p p = 0 := Int.sub_self p

theorem youdenDelta_upper {abstU abstA scale : Int}
    (hu : abstU <= scale) (ha : 0 <= abstA) :
    youdenDelta abstU abstA <= scale := by
  unfold youdenDelta
  have h1 : abstU - abstA <= abstU := by
    rw [@Int.sub_eq_add_neg abstU abstA]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg ha) abstU
    rw [Int.add_zero] at h
    exact h
  exact Int.le_trans h1 hu

theorem youdenDelta_lower {abstU abstA scale : Int}
    (hu : 0 <= abstU) (ha : abstA <= scale) :
    -scale <= youdenDelta abstU abstA := by
  unfold youdenDelta
  have h1 : -abstA <= abstU - abstA := by
    rw [@Int.sub_eq_add_neg abstU abstA]
    have h := Int.add_le_add_right hu (-abstA)
    rw [Int.zero_add] at h
    exact h
  exact Int.le_trans (Int.neg_le_neg ha) h1

theorem youdenDelta_mono_u {u1 u2 a : Int} (h : u1 <= u2) :
    youdenDelta u1 a <= youdenDelta u2 a :=
  Int.sub_le_sub_right h a

theorem youdenDelta_anti_a {u a1 a2 : Int} (h : a1 <= a2) :
    youdenDelta u a2 <= youdenDelta u a1 :=
  Int.sub_le_sub_left h u

theorem youdenDelta_oracle (scale : Int) : youdenDelta scale 0 = scale := Int.sub_zero scale

theorem youdenDelta_never (scale : Int) : youdenDelta 0 scale = -scale := Int.zero_sub scale

theorem covRate_nonneg {scale abstA : Int} (h : abstA <= scale) : 0 <= covRate scale abstA :=
  Int.sub_nonneg_of_le h

theorem covRate_le_scale {scale abstA : Int} (ha : 0 <= abstA) : covRate scale abstA <= scale := by
  unfold covRate
  rw [@Int.sub_eq_add_neg scale abstA]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg ha) scale
  rw [Int.add_zero] at h
  exact h

theorem covRate_sum_eq (scale abstA : Int) : covRate scale abstA + abstA = scale :=
  Int.sub_add_cancel scale abstA

theorem hmProd_zero_left (abstU : Int) : hmProd 0 abstU = 0 := by
  unfold hmProd
  rw [Int.mul_zero, Int.zero_mul]

theorem hmProd_zero_right (accA : Int) : hmProd accA 0 = 0 :=
  Int.mul_zero (2 * accA)

theorem hmProd_comm (a b : Int) : hmProd a b = hmProd b a := by
  unfold hmProd
  rw [Int.mul_assoc 2 a b, Int.mul_comm a b, <- Int.mul_assoc]

theorem hmProd_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= hmProd a b :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) ha) hb

theorem hmProd_diag (a : Int) : hmProd a a = 2 * (a * a) :=
  Int.mul_assoc 2 a a

theorem amGapNum_zero_diag (a : Int) : amGapNum a a = 0 := by
  unfold amGapNum
  rw [<- Int.two_mul a, Int.mul_assoc 2 a (2 * a), Int.mul_comm a (2 * a),
      Int.mul_assoc 2 a a, <- Int.mul_assoc 2 2 (a * a)]
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [h4, Int.mul_assoc 4 a a, Int.sub_self]

theorem youdenDelta_sample : youdenDelta 80 20 = 60 := rfl

theorem covRate_sample : covRate 100 20 = 80 := rfl

theorem hmProd_sample : hmProd 80 80 = 12800 := rfl

end EgoidkAbstentionHarmonicBounds
