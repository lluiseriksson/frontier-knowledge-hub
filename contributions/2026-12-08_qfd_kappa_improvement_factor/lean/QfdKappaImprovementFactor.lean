/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11172
  Davidov et al. — Q-Filtered Decoding Per-State Kappa Denominator & Surplus Theorems
  (20 theorems, Init-only).
-/

namespace QfdKappaImprovementFactor

def kappaDen (scale v uComp vComp : Int) : Int := v * uComp + (scale - v) * vComp

def kappaSurplus (scale v uComp vComp : Int) : Int := scale * uComp - kappaDen scale v uComp vComp

theorem kappaDen_nonneg {scale v uComp vComp : Int}
    (hv : 0 <= v) (hvs : v <= scale) (hu : 0 <= uComp) (hv2 : 0 <= vComp) :
    0 <= kappaDen scale v uComp vComp := by
  unfold kappaDen
  exact Int.add_nonneg (Int.mul_nonneg hv hu) (Int.mul_nonneg (Int.sub_nonneg_of_le hvs) hv2)

theorem kappaDen_diag (scale v uComp : Int) :
    kappaDen scale v uComp uComp = scale * uComp := by
  unfold kappaDen
  rw [<- Int.add_mul v (scale - v) uComp, Int.add_comm v (scale - v), Int.sub_add_cancel]

theorem kappaDen_at_zero (scale uComp vComp : Int) :
    kappaDen scale 0 uComp vComp = scale * vComp := by
  unfold kappaDen
  rw [Int.zero_mul uComp, Int.sub_zero, Int.zero_add]

theorem kappaDen_at_scale (scale uComp vComp : Int) :
    kappaDen scale scale uComp vComp = scale * uComp := by
  unfold kappaDen
  rw [Int.sub_self, Int.zero_mul vComp, Int.add_zero]

theorem kappaSurplus_factored (scale v uComp vComp : Int) :
    kappaSurplus scale v uComp vComp = (scale - v) * (uComp - vComp) := by
  unfold kappaSurplus kappaDen
  have hs : scale * uComp = v * uComp + (scale - v) * uComp := by
    rw [<- Int.add_mul v (scale - v) uComp, Int.add_comm v (scale - v), Int.sub_add_cancel]
  rw [hs]
  rw [@Int.sub_eq_add_neg (v * uComp + (scale - v) * uComp) (v * uComp + (scale - v) * vComp)]
  rw [@Int.neg_add (v * uComp) ((scale - v) * vComp)]
  rw [Int.add_comm (-(v * uComp)) (-((scale - v) * vComp))]
  rw [Int.add_assoc (v * uComp) ((scale - v) * uComp) (-((scale - v) * vComp) + -(v * uComp))]
  rw [<- Int.add_assoc ((scale - v) * uComp) (-((scale - v) * vComp)) (-(v * uComp))]
  rw [Int.add_comm ((scale - v) * uComp + -((scale - v) * vComp)) (-(v * uComp))]
  rw [<- Int.add_assoc (v * uComp) (-(v * uComp)) ((scale - v) * uComp + -((scale - v) * vComp))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg ((scale - v) * uComp) ((scale - v) * vComp)]
  rw [<- Int.mul_sub (scale - v) uComp vComp]

theorem kappaSurplus_nonneg {scale v uComp vComp : Int}
    (hvs : v <= scale) (huv : vComp <= uComp) :
    0 <= kappaSurplus scale v uComp vComp := by
  rw [kappaSurplus_factored]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hvs) (Int.sub_nonneg_of_le huv)

theorem kappaSurplus_at_scale (scale uComp vComp : Int) :
    kappaSurplus scale scale uComp vComp = 0 := by
  rw [kappaSurplus_factored, Int.sub_self, Int.zero_mul]

theorem kappaSurplus_diag (scale v uComp : Int) :
    kappaSurplus scale v uComp uComp = 0 := by
  rw [kappaSurplus_factored, Int.sub_self, Int.mul_zero]

theorem kappaDen_le_numer {scale v uComp vComp : Int}
    (hvs : v <= scale) (huv : vComp <= uComp) :
    kappaDen scale v uComp vComp <= scale * uComp := by
  have hs := kappaSurplus_nonneg hvs huv
  unfold kappaSurplus at hs
  exact Int.le_of_sub_nonneg hs

theorem kappaDen_mono_u {scale v u1 u2 vComp : Int} (hv : 0 <= v) (hu : u1 <= u2) :
    kappaDen scale v u1 vComp <= kappaDen scale v u2 vComp := by
  unfold kappaDen
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hu hv) ((scale - v) * vComp)

theorem kappaDen_mono_v {scale v uComp v1 v2 : Int} (hvs : v <= scale) (hv2 : v1 <= v2) :
    kappaDen scale v uComp v1 <= kappaDen scale v uComp v2 := by
  unfold kappaDen
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hv2 (Int.sub_nonneg_of_le hvs)) (v * uComp)

theorem kappaSurplus_mono_u {scale v u1 u2 vComp : Int} (hvs : v <= scale) (hu : u1 <= u2) :
    kappaSurplus scale v u1 vComp <= kappaSurplus scale v u2 vComp := by
  rw [kappaSurplus_factored, kappaSurplus_factored]
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hu vComp) (Int.sub_nonneg_of_le hvs)

theorem kappaSurplus_anti_v {scale v uComp v1 v2 : Int} (hvs : v <= scale) (hv2 : v1 <= v2) :
    kappaSurplus scale v uComp v2 <= kappaSurplus scale v uComp v1 := by
  rw [kappaSurplus_factored, kappaSurplus_factored]
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hv2 uComp) (Int.sub_nonneg_of_le hvs)

theorem kappaDen_linear_scale (k scale v uComp vComp : Int) :
    kappaDen (k * scale) (k * v) uComp vComp = k * kappaDen scale v uComp vComp := by
  unfold kappaDen
  rw [<- Int.mul_sub k scale v, Int.mul_assoc k v uComp, Int.mul_assoc k (scale - v) vComp]
  rw [<- Int.mul_add k (v * uComp) ((scale - v) * vComp)]

theorem kappaDen_add_comps (scale v u1 u2 v1 v2 : Int) :
    kappaDen scale v (u1 + u2) (v1 + v2) = kappaDen scale v u1 v1 + kappaDen scale v u2 v2 := by
  unfold kappaDen
  rw [Int.mul_add v u1 u2, Int.mul_add (scale - v) v1 v2]
  rw [Int.add_assoc (v * u1) (v * u2) ((scale - v) * v1 + (scale - v) * v2)]
  rw [Int.add_comm (v * u2) ((scale - v) * v1 + (scale - v) * v2)]
  rw [Int.add_assoc ((scale - v) * v1) ((scale - v) * v2) (v * u2)]
  rw [Int.add_comm ((scale - v) * v2) (v * u2)]
  rw [<- Int.add_assoc (v * u1) ((scale - v) * v1) (v * u2 + (scale - v) * v2)]

theorem kappaSurplus_conservation (scale v uComp vComp : Int) :
    kappaDen scale v uComp vComp + kappaSurplus scale v uComp vComp = scale * uComp := by
  unfold kappaSurplus
  rw [Int.add_comm (kappaDen scale v uComp vComp), Int.sub_add_cancel]

theorem kappaDen_sample : kappaDen 20 5 16 8 = 200 := rfl

theorem kappaSurplus_sample : kappaSurplus 20 5 16 8 = 120 := rfl

theorem kappaDen_diag_sample : kappaDen 10 4 6 6 = 60 := rfl

theorem kappaSurplus_diag_sample : kappaSurplus 10 4 6 6 = 0 := rfl

end QfdKappaImprovementFactor
