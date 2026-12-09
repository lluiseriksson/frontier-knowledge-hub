/-
  arXiv:2612.10872 — Participatory Budgeting Phragmen Mediant & Equal Shares Cap Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PbPhragmenMergeMediant

def remCost (c b : Int) : Int := c - b

def mergeRem (c1 b1 c2 b2 : Int) : Int := remCost (c1 + c2) (b1 + b2)

def capShare (b cap : Int) : Int := if _ : b <= cap then b else cap

def deficit (c capSum : Int) : Int := c - capSum

theorem remCost_nonneg {c b : Int} (h : b <= c) : 0 <= remCost c b :=
  Int.sub_nonneg_of_le h

theorem remCost_exact (c : Int) : remCost c c = 0 := Int.sub_self c

theorem mergeRem_additive (c1 b1 c2 b2 : Int) :
    mergeRem c1 b1 c2 b2 = remCost c1 b1 + remCost c2 b2 := by
  unfold mergeRem remCost
  rw [@Int.sub_eq_add_neg (c1 + c2) (b1 + b2), @Int.neg_add b1 b2]
  rw [@Int.sub_eq_add_neg c1 b1, @Int.sub_eq_add_neg c2 b2]
  rw [Int.add_assoc c1 c2 (-b1 + -b2), Int.add_comm c2 (-b1 + -b2)]
  rw [Int.add_assoc (-b1) (-b2) c2, Int.add_comm (-b2) c2, <- Int.add_assoc c1 (-b1) (c2 + -b2)]

theorem mediant_left {n1 s1 n2 s2 : Int} (_hs1 : 0 <= s1) (hle : n1 * s2 <= n2 * s1) :
    n1 * (s1 + s2) <= (n1 + n2) * s1 := by
  rw [Int.mul_add n1 s1 s2, Int.add_mul n1 n2 s1, Int.mul_comm n1 s1]
  exact Int.add_le_add_left hle (s1 * n1)

theorem mediant_right {n1 s1 n2 s2 : Int} (_hs2 : 0 <= s2) (hle : n1 * s2 <= n2 * s1) :
    (n1 + n2) * s2 <= n2 * (s1 + s2) := by
  rw [Int.add_mul n1 n2 s2, Int.mul_add n2 s1 s2]
  exact Int.add_le_add_right hle (n2 * s2)

theorem mediant_enclosure {n1 s1 n2 s2 : Int} (hs1 : 0 <= s1) (hs2 : 0 <= s2) (hle : n1 * s2 <= n2 * s1) :
    n1 * (s1 + s2) <= (n1 + n2) * s1 /\ (n1 + n2) * s2 <= n2 * (s1 + s2) :=
  And.intro (mediant_left hs1 hle) (mediant_right hs2 hle)

theorem phragmen_merge_left {c1 b1 s1 c2 b2 s2 : Int} (hs1 : 0 <= s1)
    (hle : remCost c1 b1 * s2 <= remCost c2 b2 * s1) :
    remCost c1 b1 * (s1 + s2) <= mergeRem c1 b1 c2 b2 * s1 := by
  rw [mergeRem_additive]
  exact mediant_left hs1 hle

theorem phragmen_merge_right {c1 b1 s1 c2 b2 s2 : Int} (hs2 : 0 <= s2)
    (hle : remCost c1 b1 * s2 <= remCost c2 b2 * s1) :
    mergeRem c1 b1 c2 b2 * s2 <= remCost c2 b2 * (s1 + s2) := by
  rw [mergeRem_additive]
  exact mediant_right hs2 hle

theorem phragmen_equal_rate {c s1 s2 : Int} (hs1 : 0 <= s1) (hle : c * s2 <= c * s1) :
    c * (s1 + s2) <= (c + c) * s1 :=
  mediant_left hs1 hle

theorem capShare_le_b (b cap : Int) : capShare b cap <= b := by
  unfold capShare
  match (inferInstance : Decidable (b <= cap)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl b
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total b cap with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem capShare_le_cap (b cap : Int) : capShare b cap <= cap := by
  unfold capShare
  match (inferInstance : Decidable (b <= cap)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl cap

theorem capShare_nonneg {b cap : Int} (hb : 0 <= b) (hc : 0 <= cap) : 0 <= capShare b cap := by
  unfold capShare
  match (inferInstance : Decidable (b <= cap)) with
  | isTrue h => rw [dite_eq_left h]; exact hb
  | isFalse h => rw [dite_eq_right h]; exact hc

theorem capShare_mono_cap {b c1 c2 : Int} (hc : c1 <= c2) :
    capShare b c1 <= capShare b c2 := by
  unfold capShare
  match (inferInstance : Decidable (b <= c1)), (inferInstance : Decidable (b <= c2)) with
  | isTrue h1, isTrue h2 => rw [dite_eq_left h1, dite_eq_left h2]; exact Int.le_refl b
  | isTrue h1, isFalse h2 => exact False.elim (h2 (Int.le_trans h1 hc))
  | isFalse h1, isTrue h2 =>
    rw [dite_eq_right h1, dite_eq_left h2]
    match Int.le_total b c1 with
    | Or.inl hle => exact False.elim (h1 hle)
    | Or.inr hge => exact hge
  | isFalse h1, isFalse h2 => rw [dite_eq_right h1, dite_eq_right h2]; exact hc

theorem capShare_mono_b {b1 b2 cap : Int} (hb : b1 <= b2) :
    capShare b1 cap <= capShare b2 cap := by
  unfold capShare
  match (inferInstance : Decidable (b1 <= cap)), (inferInstance : Decidable (b2 <= cap)) with
  | isTrue h1, isTrue h2 => rw [dite_eq_left h1, dite_eq_left h2]; exact hb
  | isTrue h1, isFalse h2 => rw [dite_eq_left h1, dite_eq_right h2]; exact h1
  | isFalse h1, isFalse h2 => rw [dite_eq_right h1, dite_eq_right h2]; exact Int.le_refl cap
  | isFalse h1, isTrue h2 => exact False.elim (h1 (Int.le_trans hb h2))

theorem capShare_idempotent (b cap : Int) : capShare (capShare b cap) cap = capShare b cap := by
  unfold capShare
  match (inferInstance : Decidable (b <= cap)) with
  | isTrue h =>
    rw [dite_eq_left h]
    match (inferInstance : Decidable (b <= cap)) with
    | isTrue h' => rw [dite_eq_left h']
    | isFalse h' => exact False.elim (h' h)
  | isFalse h =>
    rw [dite_eq_right h]
    match (inferInstance : Decidable (cap <= cap)) with
    | isTrue hc => rw [dite_eq_left hc]
    | isFalse hc => exact False.elim (hc (Int.le_refl cap))

theorem deficit_pos {c capSum : Int} (h : capSum < c) : 0 < deficit c capSum :=
  Int.sub_pos.mpr h

theorem deficit_funded (c : Int) : deficit c c = 0 := Int.sub_self c

theorem deficit_anti_cap {c s1 s2 : Int} (h : s1 <= s2) : deficit c s2 <= deficit c s1 := by
  unfold deficit
  rw [@Int.sub_eq_add_neg c s2, @Int.sub_eq_add_neg c s1]
  exact Int.add_le_add_left (Int.neg_le_neg h) c

theorem deficit_mono_cost {c1 c2 capSum : Int} (h : c1 <= c2) :
    deficit c1 capSum <= deficit c2 capSum :=
  Int.sub_le_sub_right h capSum

theorem remCost_mono_cost {c1 c2 b : Int} (h : c1 <= c2) : remCost c1 b <= remCost c2 b :=
  Int.sub_le_sub_right h b

end PbPhragmenMergeMediant
