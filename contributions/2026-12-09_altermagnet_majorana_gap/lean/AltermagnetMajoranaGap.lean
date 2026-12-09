/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11006
  Bugajewski, Dietl & Tworzydlo — Altermagnet-Superconductor BdG Dirac Gap & Anisotropy
  (20 theorems, Init-only).
-/

namespace AltermagnetMajoranaGap

def altAnisoSq (st ct m : Int) : Int :=
  (st * m) * (st * m) + (ct * m) * (ct * m)

def bdgEnergySq (eps alt delta : Int) : Int :=
  eps * eps + alt * alt + delta * delta

def pauliTraceDiagSq (a b : Int) : Int :=
  a * a + b * b

theorem am_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem altAnisoSq_factor (st ct m : Int) :
    altAnisoSq st ct m = (st * st + ct * ct) * (m * m) := by
  unfold altAnisoSq
  have hf : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  rw [hf st m, hf ct m, <- Int.add_mul (st * st) (ct * ct) (m * m)]

theorem altAnisoSq_unit_circle {st ct m : Int} (hu : st * st + ct * ct = 1) :
    altAnisoSq st ct m = m * m := by
  rw [altAnisoSq_factor, hu, Int.one_mul]

theorem altAnisoSq_nonneg (st ct m : Int) : 0 <= altAnisoSq st ct m := by
  unfold altAnisoSq
  exact Int.add_nonneg (am_sq_nonneg _) (am_sq_nonneg _)

theorem altAnisoSq_zero_m (st ct : Int) : altAnisoSq st ct 0 = 0 := by
  rw [altAnisoSq_factor, Int.mul_zero, Int.mul_zero]

theorem altAnisoSq_even_m (st ct m : Int) : altAnisoSq st ct (-m) = altAnisoSq st ct m := by
  rw [altAnisoSq_factor, altAnisoSq_factor, Int.neg_mul_neg]

theorem altAnisoSq_neel_flip (st ct m : Int) : altAnisoSq (-st) (-ct) m = altAnisoSq st ct m := by
  rw [altAnisoSq_factor, altAnisoSq_factor, Int.neg_mul_neg, Int.neg_mul_neg]

theorem altAnisoSq_scale_m (c st ct m : Int) :
    altAnisoSq st ct (c * m) = c * c * altAnisoSq st ct m := by
  rw [altAnisoSq_factor, altAnisoSq_factor]
  have hf : (c * m) * (c * m) = c * c * (m * m) := by
    rw [Int.mul_assoc c m (c * m), Int.mul_comm m (c * m), Int.mul_assoc c m m, <- Int.mul_assoc c c (m * m)]
  rw [hf, <- Int.mul_assoc (st * st + ct * ct) (c * c) (m * m)]
  rw [Int.mul_comm (st * st + ct * ct) (c * c), Int.mul_assoc (c * c) (st * st + ct * ct) (m * m)]

theorem bdgEnergySq_nonneg (eps alt delta : Int) : 0 <= bdgEnergySq eps alt delta := by
  unfold bdgEnergySq
  exact Int.add_nonneg (Int.add_nonneg (am_sq_nonneg eps) (am_sq_nonneg alt)) (am_sq_nonneg delta)

theorem bdgEnergySq_ge_deltaSq (eps alt delta : Int) :
    delta * delta <= bdgEnergySq eps alt delta := by
  unfold bdgEnergySq
  have h := Int.add_le_add_right (Int.add_nonneg (am_sq_nonneg eps) (am_sq_nonneg alt)) (delta * delta)
  rw [Int.zero_add] at h
  exact h

theorem bdgEnergySq_ge_epsSq (eps alt delta : Int) :
    eps * eps <= bdgEnergySq eps alt delta := by
  unfold bdgEnergySq
  have h1 := Int.add_le_add_left (am_sq_nonneg alt) (eps * eps)
  rw [Int.add_zero] at h1
  have h2 := Int.add_le_add_left (am_sq_nonneg delta) (eps * eps + alt * alt)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem bdgEnergySq_ge_altSq (eps alt delta : Int) :
    alt * alt <= bdgEnergySq eps alt delta := by
  unfold bdgEnergySq
  have h1 := Int.add_le_add_right (am_sq_nonneg eps) (alt * alt)
  rw [Int.zero_add] at h1
  have h2 := Int.add_le_add_left (am_sq_nonneg delta) (eps * eps + alt * alt)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem bdgEnergySq_pos_delta {eps alt delta : Int} (hd : 0 < delta) :
    0 < bdgEnergySq eps alt delta :=
  Int.lt_of_lt_of_le (Int.mul_pos hd hd) (bdgEnergySq_ge_deltaSq eps alt delta)

theorem bdgEnergySq_scale (c eps alt delta : Int) :
    bdgEnergySq (c * eps) (c * alt) (c * delta) = c * c * bdgEnergySq eps alt delta := by
  unfold bdgEnergySq
  have hf : forall x : Int, (c * x) * (c * x) = c * c * (x * x) := by
    intro x
    rw [Int.mul_assoc c x (c * x), Int.mul_comm x (c * x), Int.mul_assoc c x x, <- Int.mul_assoc c c (x * x)]
  rw [hf eps, hf alt, hf delta, <- Int.mul_add (c * c) _ _, <- Int.mul_add (c * c) _ _]

theorem bdgEnergySq_even (eps alt delta : Int) :
    bdgEnergySq (-eps) (-alt) (-delta) = bdgEnergySq eps alt delta := by
  unfold bdgEnergySq
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem bdgEnergySq_majorana_edge (delta : Int) : bdgEnergySq 0 0 delta = delta * delta := by
  unfold bdgEnergySq
  rw [Int.mul_zero, Int.add_zero, Int.zero_add]

theorem bdgEnergySq_gapless_cond {eps alt delta : Int}
    (hz : bdgEnergySq eps alt delta = 0) : delta * delta = 0 := by
  have hle := bdgEnergySq_ge_deltaSq eps alt delta
  rw [hz] at hle
  exact Int.le_antisymm hle (am_sq_nonneg delta)

theorem sq_zero_eq_zero {x : Int} (hx : x * x = 0) : x = 0 := by
  match x with
  | Int.ofNat 0 => rfl
  | Int.ofNat (k + 1) =>
    have h0 : Int.ofNat ((k + 1) * (k + 1)) = Int.ofNat 0 := hx
    cases h0
  | Int.negSucc k =>
    have hns : Int.negSucc k * Int.negSucc k = Int.ofNat ((k + 1) * (k + 1)) := rfl
    rw [hns] at hx
    cases hx

theorem bdgEnergySq_zero_implies_gapless {eps alt delta : Int}
    (hz : bdgEnergySq eps alt delta = 0) : delta = 0 :=
  sq_zero_eq_zero (bdgEnergySq_gapless_cond hz)

theorem pauliTraceDiagSq_comm (a b : Int) : pauliTraceDiagSq b a = pauliTraceDiagSq a b := by
  unfold pauliTraceDiagSq
  exact Int.add_comm (b * b) (a * a)

end AltermagnetMajoranaGap
