/-
  arXiv:2612.10898 — DiscoMol Clip Bounds, Imbalance Ratio & Reward Margin Identities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DiscoMolClipImbalance

def max2 (a b : Int) : Int := if _ : a <= b then b else a

def min2 (a b : Int) : Int := if _ : a <= b then a else b

def clipUnit (a hi : Int) : Int := min2 (max2 a 0) hi

def rewMargin (eNum eDen : Int) : Int := 2 * eNum - eDen

theorem dm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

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

theorem max2_eq_left {a b : Int} (h : b <= a) : max2 a b = a := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue hab => rw [dite_eq_left hab]; exact Int.le_antisymm h hab
  | isFalse hab => rw [dite_eq_right hab]

theorem min2_eq_left {a b : Int} (h : a <= b) : min2 a b = a := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue hab => rw [dite_eq_left hab]
  | isFalse hab => exact False.elim (hab h)

theorem clipUnit_ge_zero {hi : Int} (hhi : 0 <= hi) (a : Int) : 0 <= clipUnit a hi := by
  unfold clipUnit min2
  match (inferInstance : Decidable (max2 a 0 <= hi)) with
  | isTrue h => rw [dite_eq_left h]; exact max2_ge_right a 0
  | isFalse h => rw [dite_eq_right h]; exact hhi

theorem clipUnit_le_hi (a hi : Int) : clipUnit a hi <= hi :=
  min2_le_right (max2 a 0) hi

theorem clipUnit_fixed {a hi : Int} (h0 : 0 <= a) (hh : a <= hi) : clipUnit a hi = a := by
  unfold clipUnit
  rw [max2_eq_left h0, min2_eq_left hh]

theorem clipUnit_idempotent {hi : Int} (hhi : 0 <= hi) (a : Int) :
    clipUnit (clipUnit a hi) hi = clipUnit a hi :=
  clipUnit_fixed (clipUnit_ge_zero hhi a) (clipUnit_le_hi a hi)

theorem min2_le_max2 (a b : Int) : min2 a b <= max2 a b :=
  Int.le_trans (min2_le_left a b) (max2_ge_left a b)

theorem imb_balanced_eq (n : Int) : max2 n n = min2 n n := by
  rw [max2_eq_left (Int.le_refl n), min2_eq_left (Int.le_refl n)]

theorem min2_pos_le_max2 {n1 n2 : Int} (h1 : 0 < n1) (h2 : 0 < n2) : 0 < min2 n1 n2 := by
  unfold min2
  match (inferInstance : Decidable (n1 <= n2)) with
  | isTrue h => rw [dite_eq_left h]; exact h1
  | isFalse h => rw [dite_eq_right h]; exact h2

theorem max2_comm (a b : Int) : max2 a b = max2 b a :=
  Int.le_antisymm
    (by
      unfold max2
      match (inferInstance : Decidable (a <= b)) with
      | isTrue h => rw [dite_eq_left h]; exact max2_ge_left b a
      | isFalse h => rw [dite_eq_right h]; exact max2_ge_right b a)
    (by
      unfold max2
      match (inferInstance : Decidable (b <= a)) with
      | isTrue h => rw [dite_eq_left h]; exact max2_ge_left a b
      | isFalse h => rw [dite_eq_right h]; exact max2_ge_right a b)

theorem min2_comm (a b : Int) : min2 a b = min2 b a :=
  Int.le_antisymm
    (by
      unfold min2
      match (inferInstance : Decidable (b <= a)) with
      | isTrue h => rw [dite_eq_left h]; exact min2_le_right a b
      | isFalse h => rw [dite_eq_right h]; exact min2_le_left a b)
    (by
      unfold min2
      match (inferInstance : Decidable (a <= b)) with
      | isTrue h => rw [dite_eq_left h]; exact min2_le_right b a
      | isFalse h => rw [dite_eq_right h]; exact min2_le_left b a)

theorem rewMargin_le_pos {eNum eDen : Int} (h : eNum <= eDen) :
    rewMargin eNum eDen <= eDen := by
  unfold rewMargin
  rw [Int.two_mul eNum, @Int.sub_eq_add_neg (eNum + eNum) eDen]
  have h1 := Int.add_le_add h h
  have h2 := Int.add_le_add_right h1 (-eDen)
  rw [Int.add_assoc eDen eDen (-eDen), Int.add_right_neg, Int.add_zero] at h2
  exact h2

theorem rewMargin_ge_neg {eNum eDen : Int} (h : 0 <= eNum) :
    -eDen <= rewMargin eNum eDen := by
  unfold rewMargin
  rw [@Int.sub_eq_add_neg (2 * eNum) eDen]
  have h1 := Int.add_le_add_right (Int.mul_nonneg (by decide : (0 : Int) <= 2) h) (-eDen)
  rw [Int.zero_add] at h1
  exact h1

theorem rewMargin_at_peak (eDen : Int) : rewMargin eDen eDen = eDen := by
  unfold rewMargin
  rw [Int.two_mul eDen, Int.add_sub_cancel]

theorem rewMargin_at_zero (eDen : Int) : rewMargin 0 eDen = -eDen := by
  unfold rewMargin
  rw [Int.mul_zero, Int.zero_sub]

end DiscoMolClipImbalance
