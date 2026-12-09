/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11025
  Wang et al. — SPARE Safety-Aware Shared Control Risk Envelope & Paired Penalty
  (20 theorems, Init-only).
-/

namespace SpareSharedControlRisk

def reluPos (x : Int) : Int := if _h : 0 <= x then x else 0

def absVal (x : Int) : Int := if _h : 0 <= x then x else -x

def max2 (a b : Int) : Int := if _h : a <= b then b else a

def fullRisk (rho prox vel : Int) : Int := max2 rho (max2 prox vel)

def relPen (w rhoA rhoU : Int) : Int := w * reluPos (rhoA - rhoU)

def devSq (m u : Int) : Int := (m - u) * (m - u)

theorem reluPos_nonneg (x : Int) : 0 <= reluPos x := by
  unfold reluPos
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl 0

theorem reluPos_eq_self {x : Int} (h : 0 <= x) : reluPos x = x := by
  unfold reluPos
  exact dite_eq_left h

theorem reluPos_eq_zero {x : Int} (h : x <= 0) : reluPos x = 0 := by
  unfold reluPos
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h0 =>
    have heq : x = 0 := Int.le_antisymm h h0
    rw [dite_eq_left h0, heq]
  | isFalse h0 => exact dite_eq_right h0

theorem absVal_nonneg (x : Int) : 0 <= absVal x := by
  unfold absVal
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total 0 x with
    | Or.inl h0 => exact False.elim (h h0)
    | Or.inr h0 => exact Int.neg_nonneg_of_nonpos h0

theorem absVal_neg (x : Int) : absVal (-x) = absVal x := by
  unfold absVal
  match (inferInstance : Decidable (0 <= -x)), (inferInstance : Decidable (0 <= x)) with
  | isTrue hnx, isTrue hx =>
    rw [dite_eq_left hnx, dite_eq_left hx]
    have hx0 : x <= 0 := by
      have h1 := Int.add_le_add_left hnx x
      rw [Int.add_zero, Int.add_right_neg] at h1
      exact h1
    have heq : x = 0 := Int.le_antisymm hx0 hx
    rw [heq]
    rfl
  | isTrue hnx, isFalse hx =>
    rw [dite_eq_left hnx, dite_eq_right hx]
  | isFalse hnx, isTrue hx =>
    rw [dite_eq_right hnx, dite_eq_left hx, Int.neg_neg]
  | isFalse hnx, isFalse hx =>
    exact False.elim (match Int.le_total 0 x with | Or.inl h => hx h | Or.inr h => hnx (Int.neg_nonneg_of_nonpos h))

theorem reluPos_sub_flip (a b : Int) : reluPos (a - b) - reluPos (b - a) = a - b := by
  match Int.le_total b a with
  | Or.inl hba =>
    rw [reluPos_eq_self (Int.sub_nonneg_of_le hba), reluPos_eq_zero (Int.sub_nonpos_of_le hba), Int.sub_zero]
  | Or.inr hab =>
    rw [reluPos_eq_zero (Int.sub_nonpos_of_le hab), reluPos_eq_self (Int.sub_nonneg_of_le hab), Int.zero_sub]
    rw [@Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg, Int.add_comm (-b) a]
    rw [<- @Int.sub_eq_add_neg a b]

theorem reluPos_add_flip_eq_absVal (a b : Int) :
    reluPos (a - b) + reluPos (b - a) = absVal (a - b) := by
  match Int.le_total b a with
  | Or.inl hba =>
    have hab : 0 <= a - b := Int.sub_nonneg_of_le hba
    rw [reluPos_eq_self hab, reluPos_eq_zero (Int.sub_nonpos_of_le hba), Int.add_zero]
    unfold absVal
    rw [dite_eq_left hab]
  | Or.inr hab =>
    have hab0 : a - b <= 0 := Int.sub_nonpos_of_le hab
    have hba0 : 0 <= b - a := Int.sub_nonneg_of_le hab
    rw [reluPos_eq_zero hab0, reluPos_eq_self hba0, Int.zero_add]
    unfold absVal
    match (inferInstance : Decidable (0 <= a - b)) with
    | isFalse hnab =>
      rw [dite_eq_right hnab]
      rw [@Int.sub_eq_add_neg a b, @Int.neg_add a (-b), Int.neg_neg, Int.add_comm (-a) b]
      rw [<- @Int.sub_eq_add_neg b a]
    | isTrue h0 =>
      have heq0 : a - b = 0 := Int.le_antisymm hab0 h0
      have heqab : a = b := Int.eq_of_sub_eq_zero heq0
      rw [dite_eq_left h0, heq0, heqab, Int.sub_self]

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

theorem max2_comm (a b : Int) : max2 a b = max2 b a := by
  unfold max2
  match (inferInstance : Decidable (a <= b)), (inferInstance : Decidable (b <= a)) with
  | isTrue hab, isTrue hba =>
    rw [dite_eq_left hab, dite_eq_left hba]
    exact Int.le_antisymm hba hab
  | isTrue hab, isFalse hnba =>
    rw [dite_eq_left hab, dite_eq_right hnba]
  | isFalse hnab, isTrue hba =>
    rw [dite_eq_right hnab, dite_eq_left hba]
  | isFalse hnab, isFalse hnba =>
    exact False.elim (match Int.le_total a b with | Or.inl h => hnab h | Or.inr h => hnba h)

theorem max2_idem (a : Int) : max2 a a = a := by
  unfold max2
  rw [dite_eq_left (Int.le_refl a)]

theorem max2_le_iff {a b c : Int} : max2 a b <= c <-> (a <= c /\ b <= c) := by
  apply Iff.intro
  · intro h
    exact And.intro (Int.le_trans (max2_ge_left a b) h) (Int.le_trans (max2_ge_right a b) h)
  · intro h
    unfold max2
    match (inferInstance : Decidable (a <= b)) with
    | isTrue hab => rw [dite_eq_left hab]; exact h.2
    | isFalse hab => rw [dite_eq_right hab]; exact h.1

theorem max2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    max2 a1 b1 <= max2 a2 b2 :=
  max2_le_iff.mpr (And.intro (Int.le_trans ha (max2_ge_left a2 b2)) (Int.le_trans hb (max2_ge_right a2 b2)))

theorem fullRisk_ge_rho (rho prox vel : Int) : rho <= fullRisk rho prox vel :=
  max2_ge_left rho (max2 prox vel)

theorem fullRisk_ge_prox (rho prox vel : Int) : prox <= fullRisk rho prox vel :=
  Int.le_trans (max2_ge_left prox vel) (max2_ge_right rho (max2 prox vel))

theorem fullRisk_ge_vel (rho prox vel : Int) : vel <= fullRisk rho prox vel :=
  Int.le_trans (max2_ge_right prox vel) (max2_ge_right rho (max2 prox vel))

theorem fullRisk_mono {r1 r2 p1 p2 v1 v2 : Int} (hr : r1 <= r2) (hp : p1 <= p2) (hv : v1 <= v2) :
    fullRisk r1 p1 v1 <= fullRisk r2 p2 v2 :=
  max2_mono hr (max2_mono hp hv)

theorem relPen_nonneg {w rhoA rhoU : Int} (hw : 0 <= w) : 0 <= relPen w rhoA rhoU :=
  Int.mul_nonneg hw (reluPos_nonneg (rhoA - rhoU))

theorem relPen_zero_when_safer {w rhoA rhoU : Int} (hs : rhoA <= rhoU) :
    relPen w rhoA rhoU = 0 := by
  unfold relPen
  rw [reluPos_eq_zero (Int.sub_nonpos_of_le hs), Int.mul_zero]

theorem devSq_nonneg (m u : Int) : 0 <= devSq m u := by
  unfold devSq
  match Int.le_total 0 (m - u) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg (m - u) (m - u)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

end SpareSharedControlRisk
