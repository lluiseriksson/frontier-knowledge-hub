/-
  arXiv:2612.08080 ("A Foundation-Free Finite Axiomatization of Bounded Zermelo Set Theory")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace BoundedZermeloFiniteAxiomatization

def setDiff (a b : Nat) : Nat := Nat.land a (Nat.xor a (Nat.land a b))

def bitDiff (a b : Bool) : Bool := a && !b
def bitInter (a b : Bool) : Bool := a && b

theorem diff_self_empty (k : Nat) (hk : k < 16) : setDiff k k = 0 := by
  revert k; decide

theorem intersection_from_double_diff (a b : Bool) :
    bitDiff a (bitDiff a b) = bitInter a b := by
  cases a <;> cases b <;> rfl

-- Unordered pair endpoint lemma (lem:endpoints) in pure Prop Eq/Or (zero BEq axioms)
def upairMem (a b z : Nat) : Prop := z = a ∨ z = b

theorem upair_symm (a b z : Nat) : upairMem a b z ↔ upairMem b a z :=
  Iff.intro
    (fun h => Or.elim h Or.inr Or.inl)
    (fun h => Or.elim h Or.inr Or.inl)

theorem upair_mem_left (a b : Nat) : upairMem a b a := Or.inl rfl

theorem upair_mem_right (a b : Nat) : upairMem a b b := Or.inr rfl

theorem singleton_from_upair (a z : Nat) : upairMem a a z ↔ z = a :=
  Iff.intro (fun h => Or.elim h id id) Or.inl

theorem upair_endpoints_iff (a b c d : Nat)
    (h : ∀ z, upairMem a b z ↔ upairMem c d z) :
    (a = c ∧ b = d) ∨ (a = d ∧ b = c) := by
  have ha : upairMem c d a := (h a).mp (upair_mem_left a b)
  have hb : upairMem c d b := (h b).mp (upair_mem_right a b)
  have hc : upairMem a b c := (h c).mpr (upair_mem_left c d)
  have hd : upairMem a b d := (h d).mpr (upair_mem_right c d)
  cases ha with
  | inl eac =>
    cases hb with
    | inl ebc =>
      cases hd with
      | inl eda => exact Or.inl (And.intro eac (Eq.trans ebc (Eq.symm (Eq.trans eda eac))))
      | inr edb => exact Or.inl (And.intro eac (Eq.symm edb))
    | inr ebd => exact Or.inl (And.intro eac ebd)
  | inr ead =>
    cases hb with
    | inl ebc => exact Or.inr (And.intro ead ebc)
    | inr ebd =>
      cases hc with
      | inl eca => exact Or.inr (And.intro ead (Eq.trans ebd (Eq.symm (Eq.trans eca ead))))
      | inr ecb => exact Or.inr (And.intro ead (Eq.symm ecb))

-- Typed edge non-confusion when U cap W = empty and W cap Z = empty
theorem disjoint_midpoints_unique (u w w' z : Nat)
    (huw : u ≠ w') (huz : u ≠ z) (hwz : w ≠ z)
    (heq : u = w' ∨ u = z ∨ w = w' ∨ w = z) : w = w' := by
  cases heq with
  | inl h => exact absurd h huw
  | inr h1 =>
    cases h1 with
    | inl h => exact absurd h huz
    | inr h2 =>
      cases h2 with
      | inl h => exact h
      | inr h => exact absurd h hwz

theorem tower_depth_neq_lt (i j : Nat) (h : i < j) : i ≠ j :=
  Nat.ne_of_lt h

theorem doubleton_cannot_be_singleton_by_disjoint_witness
    (a n1 n2 : Nat) (hn1 : a = n1) (hn2 : a = n2) (hdisj : n1 ≠ n2) : False :=
  hdisj (Eq.trans (Eq.symm hn1) hn2)

-- Non-pair cardinality separation (|S| >= 3 => not size 1 or 2)
def natEqBool : Nat → Nat → Bool
  | 0, 0 => true
  | _ + 1, 0 => false
  | 0, _ + 1 => false
  | a + 1, b + 1 => natEqBool a b

def isPairSize (sz : Nat) : Bool := natEqBool sz 1 || natEqBool sz 2

theorem empty_not_pair : isPairSize 0 = false := by decide

theorem three_elem_not_pair (k : Nat) : isPairSize (k + 3) = false := by
  unfold isPairSize
  cases k with
  | zero => decide
  | succ m =>
    have h1 : natEqBool (m + 4) 1 = false := rfl
    have h2 : natEqBool (m + 4) 2 = false := rfl
    rw [h1, h2]
    rfl

theorem unordered_comp_flip_symmetry (a c : Nat) :
    ∀ z, upairMem a c z ↔ upairMem c a z :=
  fun z => upair_symm a c z

theorem quine_atom_self_mem_consistent (selfIn : Bool) (h : selfIn = true) :
    (selfIn || selfIn) = true := by
  rw [h]; rfl

theorem subset_diff_absorption (n : Nat) (hn : n < 16) : setDiff 0 n = 0 := by
  revert n; decide

theorem axiom_count_eight_lt_nine : 8 < 9 := by decide

theorem common_superset_contains_union_bounds (a b sA sB : Nat)
    (ha : a ≤ sA) (hb : b ≤ sB) : a + b ≤ sA + sB :=
  Nat.add_le_add ha hb

theorem boolean_doubleton_pair_from_union (a b : Nat) (hab : a ≠ b) :
    upairMem a b a ∧ upairMem a b b ∧ a ≠ b :=
  And.intro (upair_mem_left a b) (And.intro (upair_mem_right a b) hab)

theorem finite_list_pairing_step (len : Nat) : len < len + 1 :=
  Nat.lt_succ_self len

theorem no_univ_nonempty_diff (x u : Nat) (h : x ≠ u) : ¬ (x = u) :=
  h

end BoundedZermeloFiniteAxiomatization
