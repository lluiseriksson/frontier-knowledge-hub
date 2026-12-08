/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11363
  Song et al. — GRPO State Aliasing Total Variation Bounds
  (20 theorems, Init-only).
-/

namespace GrpoAliasingTotalVariation

def mixEntry (scale rho q pret : Int) : Int := (scale - rho) * q + rho * pret

def mixDiff (rho pa pb : Int) : Int := rho * (pa - pb)

def jLocalAvg (one q : Int) : Int := q + (one - q)

theorem jLocalAvg_const (one q : Int) : jLocalAvg one q = one := by
  unfold jLocalAvg
  rw [@Int.sub_eq_add_neg one q, Int.add_comm one (-q), <- Int.add_assoc q (-q) one, Int.add_right_neg, Int.zero_add]

theorem mixDiff_zero_rho (pa pb : Int) : mixDiff 0 pa pb = 0 := Int.zero_mul _

theorem mixDiff_eq_ret (rho pa pb : Int) : mixDiff rho pa pb = rho * pa - rho * pb :=
  Int.mul_sub rho pa pb

theorem mixDiff_equal_ret (rho p : Int) : mixDiff rho p p = 0 := by
  unfold mixDiff
  rw [Int.sub_self, Int.mul_zero]

theorem mixDiff_antisymm (rho pa pb : Int) : mixDiff rho pa pb = -(mixDiff rho pb pa) := by
  unfold mixDiff
  rw [<- Int.neg_sub pa pb, Int.mul_neg, Int.neg_neg]

theorem mixDiff_nonneg {rho pa pb : Int} (hr : 0 <= rho) (hp : pb <= pa) :
    0 <= mixDiff rho pa pb :=
  Int.mul_nonneg hr (Int.sub_nonneg_of_le hp)

theorem mixDiff_le_rho {rho pa pb : Int} (hr : 0 <= rho) (hp : pa - pb <= 1) :
    mixDiff rho pa pb <= rho := by
  unfold mixDiff
  have hm := Int.mul_le_mul_of_nonneg_left hp hr
  rw [Int.mul_one] at hm
  exact hm

theorem mixEntry_diff_eq (scale rho q pa pb : Int) :
    mixEntry scale rho q pa - mixEntry scale rho q pb = mixDiff rho pa pb := by
  unfold mixEntry mixDiff
  rw [@Int.sub_eq_add_neg ((scale - rho) * q + rho * pa) ((scale - rho) * q + rho * pb)]
  rw [@Int.neg_add ((scale - rho) * q) (rho * pb)]
  rw [Int.add_assoc ((scale - rho) * q) (rho * pa) (-((scale - rho) * q) + -(rho * pb))]
  rw [Int.add_comm (rho * pa) (-((scale - rho) * q) + -(rho * pb))]
  rw [Int.add_assoc (-((scale - rho) * q)) (-(rho * pb)) (rho * pa)]
  rw [<- Int.add_assoc ((scale - rho) * q) (-((scale - rho) * q)) (-(rho * pb) + rho * pa)]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-(rho * pb)) (rho * pa), <- @Int.sub_eq_add_neg (rho * pa) (rho * pb)]
  exact (Int.mul_sub rho pa pb).symm

theorem mixEntry_zero_rho (scale q pret : Int) : mixEntry scale 0 q pret = scale * q := by
  unfold mixEntry
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem mixEntry_full_rho (scale q pret : Int) : mixEntry scale scale q pret = scale * pret := by
  unfold mixEntry
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem mixEntry_nonneg {scale rho q pret : Int}
    (hs : rho <= scale) (hr : 0 <= rho) (hq : 0 <= q) (hp : 0 <= pret) :
    0 <= mixEntry scale rho q pret :=
  Int.add_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le hs) hq) (Int.mul_nonneg hr hp)

theorem mixEntry_mono_pret {scale rho q p1 p2 : Int} (hr : 0 <= rho) (hp : p1 <= p2) :
    mixEntry scale rho q p1 <= mixEntry scale rho q p2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hp hr) ((scale - rho) * q)

theorem mixEntry_mono_q {scale rho q1 q2 pret : Int} (hs : rho <= scale) (hq : q1 <= q2) :
    mixEntry scale rho q1 pret <= mixEntry scale rho q2 pret :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hq (Int.sub_nonneg_of_le hs)) (rho * pret)

theorem mixDiff_mono_rho {r1 r2 pa pb : Int} (hr : r1 <= r2) (hp : pb <= pa) :
    mixDiff r1 pa pb <= mixDiff r2 pa pb :=
  Int.mul_le_mul_of_nonneg_right hr (Int.sub_nonneg_of_le hp)

theorem mixEntry_add_noise (scale rho q1 q2 p1 p2 : Int) :
    mixEntry scale rho (q1 + q2) (p1 + p2) = mixEntry scale rho q1 p1 + mixEntry scale rho q2 p2 := by
  unfold mixEntry
  rw [Int.mul_add (scale - rho) q1 q2, Int.mul_add rho p1 p2]
  rw [Int.add_assoc ((scale - rho) * q1) ((scale - rho) * q2) (rho * p1 + rho * p2)]
  rw [<- Int.add_assoc ((scale - rho) * q2) (rho * p1) (rho * p2), Int.add_comm ((scale - rho) * q2) (rho * p1)]
  rw [Int.add_assoc (rho * p1) ((scale - rho) * q2) (rho * p2)]
  rw [<- Int.add_assoc ((scale - rho) * q1) (rho * p1) ((scale - rho) * q2 + rho * p2)]

theorem mixDiff_scale_rho (k rho pa pb : Int) :
    mixDiff (k * rho) pa pb = k * mixDiff rho pa pb := by
  unfold mixDiff
  rw [Int.mul_assoc k rho (pa - pb)]

theorem jLocalAvg_sample : jLocalAvg 10 3 = 10 := rfl

theorem mixEntry_sample : mixEntry 4 1 3 5 = 14 := rfl

theorem mixDiff_sample : mixDiff 2 7 3 = 8 := rfl

theorem mixEntry_zero_sample : mixEntry 5 0 4 9 = 20 := rfl

end GrpoAliasingTotalVariation
