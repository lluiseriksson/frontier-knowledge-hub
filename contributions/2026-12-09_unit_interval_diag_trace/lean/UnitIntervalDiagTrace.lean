/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10947
  Das & Sarkar — Unit Interval Diagonal Square Trace & Separating Code Cover
  (20 theorems, Init-only).
-/

namespace UnitIntervalDiagTrace

def max2 (a b : Int) : Int := if _h : a <= b then b else a

def min2 (a b : Int) : Int := if _h : a <= b then a else b

def diagLo (a b : Int) : Int := max2 a (b - 1)

def diagHi (a b : Int) : Int := min2 (a + 1) b

def diagLen (a b : Int) : Int := diagHi a b - diagLo a b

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

theorem max2_eq_right {a b : Int} (h : a <= b) : max2 a b = b := by
  unfold max2
  exact dite_eq_left h

theorem min2_eq_left {a b : Int} (h : a <= b) : min2 a b = a := by
  unfold min2
  exact dite_eq_left h

theorem min2_eq_right {a b : Int} (h : b <= a) : min2 a b = b := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue hab => rw [dite_eq_left hab]; exact Int.le_antisymm hab h
  | isFalse hab => rw [dite_eq_right hab]

theorem diagLo_unit {a b : Int} (h : b - 1 <= a) : diagLo a b = a :=
  max2_eq_left h

theorem diagHi_unit {a b : Int} (h : b <= a + 1) : diagHi a b = b :=
  min2_eq_right h

theorem diagTrace_exact {a b : Int} (_h1 : a <= b) (h2 : b <= a + 1) :
    diagLo a b = a /\ diagHi a b = b := by
  have hsub : b - 1 <= a := by
    have ha := Int.sub_le_sub_right h2 1
    rw [Int.add_sub_cancel] at ha
    exact ha
  exact And.intro (diagLo_unit hsub) (diagHi_unit h2)

theorem diagLen_unit {a b : Int} (h1 : a <= b) (h2 : b <= a + 1) :
    diagLen a b = b - a := by
  unfold diagLen
  have ht := diagTrace_exact h1 h2
  rw [ht.1, ht.2]

theorem diagLen_nonneg_unit {a b : Int} (h1 : a <= b) (h2 : b <= a + 1) :
    0 <= diagLen a b := by
  rw [diagLen_unit h1 h2]
  exact Int.sub_nonneg_of_le h1

theorem diagLen_le_one_unit {a b : Int} (h1 : a <= b) (h2 : b <= a + 1) :
    diagLen a b <= 1 := by
  rw [diagLen_unit h1 h2]
  have ha := Int.sub_le_sub_right h2 a
  rw [Int.add_comm a 1, Int.add_sub_cancel] at ha
  exact ha

theorem diagLo_shift (a b s : Int) : diagLo (a + s) (b + s) = diagLo a b + s := by
  unfold diagLo max2
  have hs : (b + s) - 1 = (b - 1) + s := by
    rw [@Int.sub_eq_add_neg (b + s) 1, Int.add_assoc b s (-1), Int.add_comm s (-1)]
    rw [<- Int.add_assoc b (-1) s, <- @Int.sub_eq_add_neg b 1]
  rw [hs]
  match (inferInstance : Decidable (a + s <= (b - 1) + s)), (inferInstance : Decidable (a <= b - 1)) with
  | isTrue h1, isTrue h2 => rw [dite_eq_left h1, dite_eq_left h2]
  | isFalse h1, isFalse h2 => rw [dite_eq_right h1, dite_eq_right h2]
  | isTrue h1, isFalse h2 =>
    exact False.elim (h2 (by
      have hr := Int.sub_le_sub_right h1 s
      rw [Int.add_sub_cancel, Int.add_sub_cancel] at hr
      exact hr))
  | isFalse h1, isTrue h2 =>
    exact False.elim (h1 (Int.add_le_add_right h2 s))

theorem diagHi_shift (a b s : Int) : diagHi (a + s) (b + s) = diagHi a b + s := by
  unfold diagHi min2
  have hs : (a + s) + 1 = (a + 1) + s := by
    rw [Int.add_assoc a s 1, Int.add_comm s 1, <- Int.add_assoc a 1 s]
  rw [hs]
  match (inferInstance : Decidable ((a + 1) + s <= b + s)), (inferInstance : Decidable (a + 1 <= b)) with
  | isTrue h1, isTrue h2 => rw [dite_eq_left h1, dite_eq_left h2]
  | isFalse h1, isFalse h2 => rw [dite_eq_right h1, dite_eq_right h2]
  | isTrue h1, isFalse h2 =>
    exact False.elim (h2 (by
      have hr := Int.sub_le_sub_right h1 s
      rw [Int.add_sub_cancel, Int.add_sub_cancel] at hr
      exact hr))
  | isFalse h1, isTrue h2 =>
    exact False.elim (h1 (Int.add_le_add_right h2 s))

theorem diagLen_shift_invariance (a b s : Int) : diagLen (a + s) (b + s) = diagLen a b := by
  unfold diagLen
  rw [diagHi_shift, diagLo_shift]
  rw [@Int.sub_eq_add_neg (diagHi a b + s) (diagLo a b + s), @Int.neg_add (diagLo a b) s]
  rw [Int.add_assoc (diagHi a b) s (-diagLo a b + -s), Int.add_comm s (-diagLo a b + -s)]
  rw [Int.add_assoc (-diagLo a b) (-s) s, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg (diagHi a b) (diagLo a b)]

theorem sepCode_pigeonhole {uPQ uQP : Int} (h : 1 <= uPQ + uQP) :
    1 <= 2 * max2 uPQ uQP := by
  have hm := Int.add_le_add (max2_ge_left uPQ uQP) (max2_ge_right uPQ uQP)
  rw [<- Int.two_mul (max2 uPQ uQP)] at hm
  exact Int.le_trans h hm

theorem sepCode_cover_trans {xa xb uPQ : Int} (h1 : uPQ <= xa + xb) (h2 : 1 <= 2 * uPQ) :
    1 <= 2 * (xa + xb) :=
  Int.le_trans h2 (Int.mul_le_mul_of_nonneg_left h1 (by decide))

theorem diagLen_point (a : Int) : diagLen a a = 0 := by
  rw [diagLen_unit (Int.le_refl a)]
  · exact Int.sub_self a
  · have h := Int.add_le_add_left (by decide : (0 : Int) <= 1) a
    rw [Int.add_zero] at h
    exact h

end UnitIntervalDiagTrace
