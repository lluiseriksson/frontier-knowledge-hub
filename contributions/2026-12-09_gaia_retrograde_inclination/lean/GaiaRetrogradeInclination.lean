/-
  arXiv:2612.10883 — Gaia DR4 Retrograde-Symmetric Mutual Inclination & Chi2 Drop Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace GaiaRetrogradeInclination

def absInt (x : Int) : Int := if _ : 0 <= x then x else -x

def min2 (a b : Int) : Int := if _ : a <= b then a else b

def phiMin (iOut iIn : Int) : Int := min2 (absInt (iOut - iIn)) (absInt (iOut - (180 - iIn)))

def chiDrop (c0 cBest : Int) : Int := c0 - cBest

theorem absInt_nonneg (x : Int) : 0 <= absInt x := by
  unfold absInt
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total 0 x with
    | Or.inl hx => exact False.elim (h hx)
    | Or.inr hx => exact Int.neg_nonneg_of_nonpos hx

theorem absInt_zero : absInt 0 = 0 := by
  unfold absInt
  match (inferInstance : Decidable ((0 : Int) <= 0)) with
  | isTrue h => rw [dite_eq_left h]
  | isFalse h => exact False.elim (h (Int.le_refl 0))

theorem absInt_neg (x : Int) : absInt (-x) = absInt x := by
  unfold absInt
  match (inferInstance : Decidable (0 <= -x)), (inferInstance : Decidable (0 <= x)) with
  | isTrue h1, isTrue h2 =>
    rw [dite_eq_left h1, dite_eq_left h2]
    have hx0 : x = 0 := Int.le_antisymm (Int.neg_nonneg.mp h1) h2
    rw [hx0, Int.neg_zero]
  | isTrue h1, isFalse h2 => rw [dite_eq_left h1, dite_eq_right h2]
  | isFalse h1, isTrue h2 => rw [dite_eq_right h1, dite_eq_left h2, Int.neg_neg]
  | isFalse h1, isFalse h2 =>
    have hnx := Int.le_total 0 (-x)
    match hnx with
    | Or.inl hp => exact False.elim (h1 hp)
    | Or.inr hn =>
      match Int.le_total 0 x with
      | Or.inl hx => exact False.elim (h2 hx)
      | Or.inr _ =>
        have hpos := Int.neg_le_neg hn
        rw [Int.neg_zero, Int.neg_neg] at hpos
        exact False.elim (h2 hpos)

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

theorem min2_comm (a b : Int) : min2 a b = min2 b a := by
  apply Int.le_antisymm
  · unfold min2
    match (inferInstance : Decidable (b <= a)) with
    | isTrue h => rw [dite_eq_left h]; exact min2_le_right a b
    | isFalse h => rw [dite_eq_right h]; exact min2_le_left a b
  · unfold min2
    match (inferInstance : Decidable (a <= b)) with
    | isTrue h => rw [dite_eq_left h]; exact min2_le_right b a
    | isFalse h => rw [dite_eq_right h]; exact min2_le_left b a

theorem min2_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= min2 a b := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact ha
  | isFalse h => rw [dite_eq_right h]; exact hb

theorem min2_zero_left {b : Int} (hb : 0 <= b) : min2 0 b = 0 := by
  unfold min2
  match (inferInstance : Decidable (0 <= b)) with
  | isTrue h => rw [dite_eq_left h]
  | isFalse h => exact False.elim (h hb)

theorem min2_zero_right {a : Int} (ha : 0 <= a) : min2 a 0 = 0 := by
  rw [min2_comm]
  exact min2_zero_left ha

theorem phiMin_nonneg (iOut iIn : Int) : 0 <= phiMin iOut iIn :=
  min2_nonneg (absInt_nonneg _) (absInt_nonneg _)

theorem phiMin_coplanar (i : Int) : phiMin i i = 0 := by
  unfold phiMin
  rw [Int.sub_self, absInt_zero]
  exact min2_zero_left (absInt_nonneg _)

theorem phiMin_retrograde (i : Int) : phiMin i (180 - i) = 0 := by
  unfold phiMin
  have hs : 180 - (180 - i) = i := by
    rw [@Int.sub_eq_add_neg 180 (180 - i), @Int.sub_eq_add_neg 180 i, @Int.neg_add 180 (-i), Int.neg_neg]
    rw [<- Int.add_assoc 180 (-180) i, Int.add_right_neg, Int.zero_add]
  rw [hs, Int.sub_self, absInt_zero]
  exact min2_zero_right (absInt_nonneg _)

theorem phiMin_mirror_in (iOut iIn : Int) : phiMin iOut (180 - iIn) = phiMin iOut iIn := by
  unfold phiMin
  have hs : 180 - (180 - iIn) = iIn := by
    rw [@Int.sub_eq_add_neg 180 (180 - iIn), @Int.sub_eq_add_neg 180 iIn, @Int.neg_add 180 (-iIn), Int.neg_neg]
    rw [<- Int.add_assoc 180 (-180) iIn, Int.add_right_neg, Int.zero_add]
  rw [hs]
  exact min2_comm _ _

theorem phiMin_mirror_out (iOut iIn : Int) : phiMin (180 - iOut) iIn = phiMin iOut iIn := by
  unfold phiMin
  have neg_sub : forall x y : Int, -(x - y) = y - x := by
    intro x y
    rw [@Int.sub_eq_add_neg x y, @Int.neg_add x (-y), Int.neg_neg, Int.add_comm (-x) y, <- @Int.sub_eq_add_neg y x]
  have h1 : (180 - iOut) - iIn = -(iOut - (180 - iIn)) := by
    rw [neg_sub, Int.sub_sub, Int.sub_sub, Int.add_comm iOut iIn]
  have h2 : (180 - iOut) - (180 - iIn) = -(iOut - iIn) := by
    rw [neg_sub, @Int.sub_eq_add_neg (180 - iOut) (180 - iIn), @Int.sub_eq_add_neg 180 iOut, @Int.sub_eq_add_neg 180 iIn]
    rw [@Int.neg_add 180 (-iIn), Int.neg_neg, Int.add_assoc 180 (-iOut) (-180 + iIn)]
    rw [Int.add_comm (-iOut) (-180 + iIn), Int.add_assoc (-180) iIn (-iOut)]
    rw [<- Int.add_assoc 180 (-180) (iIn + -iOut), Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg iIn iOut]
  rw [h1, h2, absInt_neg, absInt_neg]
  exact min2_comm _ _

theorem phiMin_symm (iOut iIn : Int) : phiMin iIn iOut = phiMin iOut iIn := by
  unfold phiMin
  have neg_sub : forall x y : Int, -(x - y) = y - x := by
    intro x y
    rw [@Int.sub_eq_add_neg x y, @Int.neg_add x (-y), Int.neg_neg, Int.add_comm (-x) y, <- @Int.sub_eq_add_neg y x]
  have h1 : iIn - iOut = -(iOut - iIn) := (neg_sub iOut iIn).symm
  have h2 : iIn - (180 - iOut) = iOut - (180 - iIn) := by
    rw [@Int.sub_eq_add_neg iIn (180 - iOut), @Int.sub_eq_add_neg 180 iOut, @Int.neg_add 180 (-iOut), Int.neg_neg]
    rw [Int.add_comm (-180) iOut, <- Int.add_assoc iIn iOut (-180)]
    rw [@Int.sub_eq_add_neg iOut (180 - iIn), @Int.sub_eq_add_neg 180 iIn, @Int.neg_add 180 (-iIn), Int.neg_neg]
    rw [Int.add_comm (-180) iIn, <- Int.add_assoc iOut iIn (-180), Int.add_comm iOut iIn]
  rw [h1, h2, absInt_neg]

theorem chiDrop_nonneg {c0 cBest : Int} (h : cBest <= c0) : 0 <= chiDrop c0 cBest :=
  Int.sub_nonneg_of_le h

theorem chiDrop_zero_eq (c : Int) : chiDrop c c = 0 := Int.sub_self c

theorem chiDrop_add_two (c0a cBa c0b cBb : Int) :
    chiDrop (c0a + c0b) (cBa + cBb) = chiDrop c0a cBa + chiDrop c0b cBb := by
  unfold chiDrop
  rw [@Int.sub_eq_add_neg (c0a + c0b) (cBa + cBb), @Int.neg_add cBa cBb]
  rw [@Int.sub_eq_add_neg c0a cBa, @Int.sub_eq_add_neg c0b cBb]
  rw [Int.add_assoc c0a c0b (-cBa + -cBb), Int.add_comm c0b (-cBa + -cBb)]
  rw [Int.add_assoc (-cBa) (-cBb) c0b, Int.add_comm (-cBb) c0b, <- Int.add_assoc c0a (-cBa) (c0b + -cBb)]

theorem chiDrop_mono_base {c0a c0b cBest : Int} (h : c0a <= c0b) :
    chiDrop c0a cBest <= chiDrop c0b cBest :=
  Int.sub_le_sub_right h cBest

theorem chiDrop_anti_best {c0 c1 c2 : Int} (h : c1 <= c2) :
    chiDrop c0 c2 <= chiDrop c0 c1 := by
  unfold chiDrop
  rw [@Int.sub_eq_add_neg c0 c2, @Int.sub_eq_add_neg c0 c1]
  exact Int.add_le_add_left (Int.neg_le_neg h) c0

end GaiaRetrogradeInclination
