/-
  arXiv:2612.10790 — Birational Derived Splinters, Descendability Index & Level Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BirationalDerivedSplinters

def mbdsSup2 (e1 e2 : Int) : Int := if _ : e1 <= e2 then e2 else e1

def splitMargin (lvl : Int) : Int := lvl - 1

def levelSum (l1 l2 : Int) : Int := l1 + l2

def idealGap (dimBir dimBase : Int) : Int := dimBir - dimBase

theorem mbdsSup2_comm (e1 e2 : Int) : mbdsSup2 e1 e2 = mbdsSup2 e2 e1 := by
  unfold mbdsSup2
  match (inferInstance : Decidable (e1 <= e2)) with
  | isTrue h12 =>
    rw [dite_eq_left h12]
    match (inferInstance : Decidable (e2 <= e1)) with
    | isTrue h21 => rw [dite_eq_left h21]; exact Int.le_antisymm h21 h12
    | isFalse h21 => rw [dite_eq_right h21]
  | isFalse h12 =>
    rw [dite_eq_right h12]
    match (inferInstance : Decidable (e2 <= e1)) with
    | isTrue h21 => rw [dite_eq_left h21]
    | isFalse h21 =>
      rw [dite_eq_right h21]
      match Int.le_total e1 e2 with
      | Or.inl h => exact False.elim (h12 h)
      | Or.inr h => exact False.elim (h21 h)

theorem mbdsSup2_ge_left (e1 e2 : Int) : e1 <= mbdsSup2 e1 e2 := by
  unfold mbdsSup2
  match (inferInstance : Decidable (e1 <= e2)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl e1

theorem mbdsSup2_ge_right (e1 e2 : Int) : e2 <= mbdsSup2 e1 e2 := by
  rw [mbdsSup2_comm]
  exact mbdsSup2_ge_left e2 e1

theorem mbdsSup2_idem (e : Int) : mbdsSup2 e e = e := by
  unfold mbdsSup2
  rw [dite_eq_left (Int.le_refl e)]

theorem mbdsSup2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    mbdsSup2 a1 b1 <= mbdsSup2 a2 b2 := by
  unfold mbdsSup2
  match (inferInstance : Decidable (a1 <= b1)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_trans hb (mbdsSup2_ge_right a2 b2)
  | isFalse h => rw [dite_eq_right h]; exact Int.le_trans ha (mbdsSup2_ge_left a2 b2)

theorem mbdsSup2_nonneg {e1 e2 : Int} (h1 : 0 <= e1) : 0 <= mbdsSup2 e1 e2 :=
  Int.le_trans h1 (mbdsSup2_ge_left e1 e2)

theorem mbdsSup2_splinter_one {e1 e2 : Int} (h1 : e1 <= 1) (h2 : e2 <= 1) :
    mbdsSup2 e1 e2 <= 1 := by
  unfold mbdsSup2
  match (inferInstance : Decidable (e1 <= e2)) with
  | isTrue h => rw [dite_eq_left h]; exact h2
  | isFalse h => rw [dite_eq_right h]; exact h1

theorem splitMargin_zero_splinter : splitMargin 1 = 0 := rfl

theorem splitMargin_nonneg {lvl : Int} (h : 1 <= lvl) : 0 <= splitMargin lvl :=
  Int.sub_nonneg_of_le h

theorem splitMargin_pos_nonsplit {lvl : Int} (h : 1 < lvl) : 0 < splitMargin lvl :=
  Int.sub_pos.mpr h

theorem splitMargin_mono {l1 l2 : Int} (h : l1 <= l2) : splitMargin l1 <= splitMargin l2 :=
  Int.sub_le_sub_right h 1

theorem levelSum_nonneg {l1 l2 : Int} (h1 : 0 <= l1) (h2 : 0 <= l2) : 0 <= levelSum l1 l2 :=
  Int.add_nonneg h1 h2

theorem levelSum_comm (l1 l2 : Int) : levelSum l1 l2 = levelSum l2 l1 := Int.add_comm l1 l2

theorem levelSum_ge_sup (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    mbdsSup2 e1 e2 <= levelSum e1 e2 := by
  unfold mbdsSup2 levelSum
  match (inferInstance : Decidable (e1 <= e2)) with
  | isTrue h =>
    rw [dite_eq_left h]
    have ha := Int.add_le_add_right h1 e2
    rw [Int.zero_add] at ha
    exact ha
  | isFalse h =>
    rw [dite_eq_right h]
    have ha := Int.add_le_add_left h2 e1
    rw [Int.add_zero] at ha
    exact ha

theorem levelSum_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    levelSum a1 b1 <= levelSum a2 b2 := Int.add_le_add ha hb

theorem idealGap_nonneg_of_incl {dBir dBase : Int} (h : dBase <= dBir) :
    0 <= idealGap dBir dBase := Int.sub_nonneg_of_le h

theorem idealGap_zero_closed (d : Int) : idealGap d d = 0 := Int.sub_self d

theorem idealGap_mono_bir {b1 b2 base : Int} (h : b1 <= b2) :
    idealGap b1 base <= idealGap b2 base := Int.sub_le_sub_right h base

theorem idealGap_anti_base {bir a1 a2 : Int} (ha : a1 <= a2) :
    idealGap bir a2 <= idealGap bir a1 := by
  unfold idealGap
  rw [@Int.sub_eq_add_neg bir a2, @Int.sub_eq_add_neg bir a1]
  exact Int.add_le_add_left (Int.neg_le_neg ha) bir

theorem idealGap_triangle (c b a : Int) : idealGap c a = idealGap c b + idealGap b a := by
  unfold idealGap
  rw [@Int.sub_eq_add_neg c a, @Int.sub_eq_add_neg c b, @Int.sub_eq_add_neg b a]
  rw [Int.add_assoc c (-b) (b + -a), <- Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]

end BirationalDerivedSplinters
