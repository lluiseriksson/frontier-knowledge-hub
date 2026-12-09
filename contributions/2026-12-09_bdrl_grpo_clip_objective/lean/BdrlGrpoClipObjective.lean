/-
  arXiv:2612.10870 — BDRL GRPO Pessimistic Clipping, Sigmoid Reward & KL Regularization Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BdrlGrpoClipObjective

def min2 (a b : Int) : Int := if _ : a <= b then a else b

def max2 (a b : Int) : Int := if _ : a <= b then b else a

def clipI (x lo hi : Int) : Int := min2 (max2 x lo) hi

def grpoTerm (rho adv lo hi : Int) : Int := min2 (rho * adv) (clipI rho lo hi * adv)

def klRegObj (jGrpo beta kl : Int) : Int := jGrpo - beta * kl

def rewDen (e : Int) : Int := 1 + e

theorem min2_le_left (a b : Int) : min2 a b <= a := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl a
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem min2_le_right (a b : Int) : min2 a b <= b := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl b

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl b
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem clipI_le_hi (x lo hi : Int) : clipI x lo hi <= hi :=
  min2_le_right (max2 x lo) hi

theorem clipI_ge_lo {lo hi : Int} (hlh : lo <= hi) (x : Int) : lo <= clipI x lo hi := by
  unfold clipI min2
  match (inferInstance : Decidable (max2 x lo <= hi)) with
  | isTrue h => rw [dite_eq_left h]; exact max2_ge_right x lo
  | isFalse h => rw [dite_eq_right h]; exact hlh

theorem clipI_fixed {x lo hi : Int} (hl : lo <= x) (hh : x <= hi) : clipI x lo hi = x := by
  unfold clipI max2 min2
  match (inferInstance : Decidable (x <= lo)) with
  | isTrue hxl =>
    rw [dite_eq_left hxl]
    have hxlo : x = lo := Int.le_antisymm hxl hl
    rw [<- hxlo]
    match (inferInstance : Decidable (x <= hi)) with
    | isTrue hxh => rw [dite_eq_left hxh]
    | isFalse hxh => exact False.elim (hxh hh)
  | isFalse hxl =>
    rw [dite_eq_right hxl]
    match (inferInstance : Decidable (x <= hi)) with
    | isTrue hxh => rw [dite_eq_left hxh]
    | isFalse hxh => exact False.elim (hxh hh)

theorem clipI_idempotent {lo hi : Int} (hlh : lo <= hi) (x : Int) :
    clipI (clipI x lo hi) lo hi = clipI x lo hi :=
  clipI_fixed (clipI_ge_lo hlh x) (clipI_le_hi x lo hi)

theorem grpoTerm_le_unclipped (rho adv lo hi : Int) :
    grpoTerm rho adv lo hi <= rho * adv :=
  min2_le_left (rho * adv) (clipI rho lo hi * adv)

theorem grpoTerm_le_clipped (rho adv lo hi : Int) :
    grpoTerm rho adv lo hi <= clipI rho lo hi * adv :=
  min2_le_right (rho * adv) (clipI rho lo hi * adv)

theorem grpoTerm_le_hi_pos {rho adv lo hi : Int} (ha : 0 <= adv) :
    grpoTerm rho adv lo hi <= hi * adv :=
  Int.le_trans (grpoTerm_le_clipped rho adv lo hi) (Int.mul_le_mul_of_nonneg_right (clipI_le_hi rho lo hi) ha)

theorem grpoTerm_ge_lo_pos {rho adv lo hi : Int} (ha : 0 <= adv) (hlh : lo <= hi) (hr : lo <= rho) :
    lo * adv <= grpoTerm rho adv lo hi := by
  unfold grpoTerm min2
  have h1 : lo * adv <= rho * adv := Int.mul_le_mul_of_nonneg_right hr ha
  have h2 : lo * adv <= clipI rho lo hi * adv := Int.mul_le_mul_of_nonneg_right (clipI_ge_lo hlh rho) ha
  match (inferInstance : Decidable (rho * adv <= clipI rho lo hi * adv)) with
  | isTrue h => rw [dite_eq_left h]; exact h1
  | isFalse h => rw [dite_eq_right h]; exact h2

theorem grpoTerm_zero_adv (rho lo hi : Int) : grpoTerm rho 0 lo hi = 0 := by
  unfold grpoTerm min2
  rw [Int.mul_zero, Int.mul_zero]
  match (inferInstance : Decidable ((0 : Int) <= 0)) with
  | isTrue h => rw [dite_eq_left h]
  | isFalse h => exact False.elim (h (Int.le_refl 0))

theorem grpoTerm_on_policy {rho adv lo hi : Int} (hl : lo <= rho) (hh : rho <= hi) :
    grpoTerm rho adv lo hi = rho * adv := by
  unfold grpoTerm min2
  rw [clipI_fixed hl hh]
  match (inferInstance : Decidable (rho * adv <= rho * adv)) with
  | isTrue h => rw [dite_eq_left h]
  | isFalse h => exact False.elim (h (Int.le_refl (rho * adv)))

theorem klRegObj_le_grpo {jGrpo beta kl : Int} (hb : 0 <= beta) (hk : 0 <= kl) :
    klRegObj jGrpo beta kl <= jGrpo := by
  unfold klRegObj
  rw [@Int.sub_eq_add_neg jGrpo (beta * kl)]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (Int.mul_nonneg hb hk)) jGrpo
  rw [Int.add_zero] at h
  exact h

theorem klRegObj_zero_kl (jGrpo beta : Int) : klRegObj jGrpo beta 0 = jGrpo := by
  unfold klRegObj
  rw [Int.mul_zero, Int.sub_zero]

theorem klRegObj_zero_beta (jGrpo kl : Int) : klRegObj jGrpo 0 kl = jGrpo := by
  unfold klRegObj
  rw [Int.zero_mul, Int.sub_zero]

theorem klRegObj_anti_kl {jGrpo beta k1 k2 : Int} (hb : 0 <= beta) (hk : k1 <= k2) :
    klRegObj jGrpo beta k2 <= klRegObj jGrpo beta k1 := by
  unfold klRegObj
  rw [@Int.sub_eq_add_neg jGrpo (beta * k2), @Int.sub_eq_add_neg jGrpo (beta * k1)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hk hb)) jGrpo

theorem rewDen_ge_one {e : Int} (he : 0 <= e) : 1 <= rewDen e := by
  unfold rewDen
  have h := Int.add_le_add_left he 1
  rw [Int.add_zero] at h
  exact h

theorem rewDen_pos {e : Int} (he : 0 <= e) : 0 < rewDen e :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (rewDen_ge_one he)

end BdrlGrpoClipObjective
