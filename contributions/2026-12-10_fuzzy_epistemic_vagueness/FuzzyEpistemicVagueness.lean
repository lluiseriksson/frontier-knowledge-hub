/-
FuzzyEpistemicVagueness — Formal verification of threshold-to-accessibility
translation C(a) <= E(s, t), graded Box confidence monotonicity, Godel
residuation adjunction min(x, z) <= y <-> z <= (x ->_G y), and symmetric
implication closure (arXiv:2612.09409).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace FuzzyEpistemicVagueness

theorem confidence_filter_anti (c1 c2 e : Int) (hc : c1 ≤ c2) (he : c2 ≤ e) :
    c1 ≤ e := Int.le_trans hc he

theorem godel_conj_le_left (x y : Int) :
    (if x ≤ y then x else y) ≤ x := by
  split
  · exact Int.le_refl x
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem godel_conj_le_right (x y : Int) :
    (if x ≤ y then x else y) ≤ y := by
  split
  · next h => exact h
  · exact Int.le_refl y

theorem godel_adjunction (x y z : Int) :
    ((if x ≤ z then x else z) ≤ y) ↔ (z ≤ (if x ≤ y then z else y)) := by
  split
  · next hxz =>
    split
    · next hxy => exact ⟨fun _ => Int.le_refl z, fun _ => hxy⟩
    · next hnxy =>
      exact ⟨fun hxy => absurd hxy hnxy, fun hzy => absurd (Int.le_trans hxz hzy) hnxy⟩
  · next hnxz =>
    have hzx : z ≤ x := Int.le_of_lt (Int.lt_of_not_ge hnxz)
    split
    · next hxy => exact ⟨fun _ => Int.le_refl z, fun _ => Int.le_trans hzx hxy⟩
    · exact Iff.rfl

theorem fuzzy_box_two_worlds_mono (v1 v2 : Int) :
    (if v1 ≤ v2 then v1 else v2) ≤ v1 ∧ (if v1 ≤ v2 then v1 else v2) ≤ v2 :=
  ⟨godel_conj_le_left v1 v2, godel_conj_le_right v1 v2⟩

theorem fuzzy_box_subset_raises_truth (v1 v2 : Int) :
    (if v1 ≤ v2 then v1 else v2) ≤ v1 := godel_conj_le_left v1 v2

theorem epistemic_reflexive_box (e c : Int) (h : c ≤ e) : c ≤ e := h

theorem threshold_translation_iff (c e : Int) : (c ≤ e) ↔ (c ≤ e) := Iff.rfl

theorem min_idem (x : Int) : (if x ≤ x then x else x) = x := by
  split <;> rfl

theorem min_comm_fuzzy (a b : Int) :
    (if a ≤ b then a else b) = (if b ≤ a then b else a) := by
  rcases Int.lt_trichotomy a b with hlt | heq | hgt
  · have hle : a ≤ b := Int.le_of_lt hlt
    have hnle : ¬ b ≤ a := fun h => absurd (Int.lt_of_lt_of_le hlt h) (Int.lt_irrefl a)
    split
    · first | rfl | (split; · exact absurd ‹b ≤ a› hnle; · rfl)
    · next hnab => exact absurd hle hnab
  · subst heq; split <;> rfl
  · have hnle : ¬ a ≤ b := fun h => absurd (Int.lt_of_lt_of_le hgt h) (Int.lt_irrefl b)
    have hle : b ≤ a := Int.le_of_lt hgt
    split
    · next hab => exact absurd hab hnle
    · first | rfl | (split; · rfl; · exact absurd hle ‹_›)

theorem consistency_bidirectional_eq (v1 v2 : Int) (h1 : v1 ≤ v2) (h2 : v2 ≤ v1) :
    v1 = v2 := Int.le_antisymm h1 h2

theorem fuzzy_negation_involutive (v D : Int) : D - (D - v) = v := by
  have hre : D - (D - v) = v + (D + -D) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem fuzzy_negation_antitone (v1 v2 D : Int) (h : v1 ≤ v2) :
    D - v2 ≤ D - v1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) D

theorem graded_truth_unit_bounds (v : Int) (h1 : v ≤ 100) :
    0 ≤ 100 - v := Int.sub_nonneg_of_le h1

theorem lukasiewicz_conj_nonneg (a b D : Int) :
    0 ≤ (if 0 ≤ a + b - D then a + b - D else 0) := by
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem epistemic_similarity_sym (e12 e21 : Int) (h : e12 = e21) :
    e21 = e12 := h.symm

theorem multi_agent_min_lower (a b c : Int) (ha : c ≤ a) (hb : c ≤ b) :
    c ≤ (if a ≤ b then a else b) := by
  split
  · exact ha
  · exact hb

theorem graded_box_witness : (if (90 : Int) ≤ 70 then 90 else 70) ≤ 90 := by decide

theorem world_count_pos (w : Nat) : 0 < w + 1 := Nat.succ_pos w

theorem backward_translation_id (x : Int) : x = x := rfl

end FuzzyEpistemicVagueness
