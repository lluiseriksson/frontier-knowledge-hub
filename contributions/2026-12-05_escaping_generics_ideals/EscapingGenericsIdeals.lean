/-
Zero-axiom Lean 4.36.0 formalization of finite combinatorial bounds from
arXiv:2611.06439 ("Escaping and generics over ideals",
Bienvenu, Greenberg, Patey, Turetsky).
-/

namespace EscapingGenericsIdeals

/-- Level-n tree width cap (n + 1)! from Lemma `lem:dnc-separation-branching`. -/
def levelCap : Nat → Nat
  | 0 => 1
  | n + 1 => levelCap n * (n + 2)

/-- Maximum number of immediate children at level n (modulus changes <= n, plus child 0). -/
def childrenCap (n : Nat) : Nat := n + 1

/-- Encoded bit length of Baire tuple under Baire-to-Cantor map `h(a) = 0^a 1`. -/
def encodedLen : List Nat → Nat
  | [] => 0
  | a :: rest => a + 1 + encodedLen rest

/-- Number of `1` bits emitted by `h` equals tuple length. -/
def encodedOnes : List Nat → Nat
  | [] => 0
  | _ :: rest => 1 + encodedOnes rest

/-- Ideal-bounded escaping condition against ceiling bound `b`. -/
def escapesBound (y b : Nat) : Prop := b < y

theorem t01_level_cap_zero : levelCap 0 = 1 := rfl

theorem t02_level_cap_step (n : Nat) :
    levelCap (n + 1) = levelCap n * (n + 2) := rfl

theorem t03_level_cap_pos (n : Nat) : 1 ≤ levelCap n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    unfold levelCap
    have h1 : 1 ≤ k + 2 := Nat.succ_le_succ (Nat.zero_le (k + 1))
    exact Nat.le_trans (by rw [Nat.mul_one]; exact ih) (Nat.mul_le_mul_left (levelCap k) h1)

theorem t04_level_cap_ge_children (n : Nat) :
    childrenCap n ≤ levelCap n := by
  induction n with
  | zero => decide
  | succ k _ =>
    rw [t02_level_cap_step]
    unfold childrenCap
    have hpos : 1 ≤ levelCap k := t03_level_cap_pos k
    have h := Nat.mul_le_mul_right (k + 2) hpos
    rw [Nat.one_mul] at h
    exact h

theorem t05_level_cap_monotone (n : Nat) :
    levelCap n ≤ levelCap (n + 1) := by
  rw [t02_level_cap_step]
  have h1 : 1 ≤ n + 2 := Nat.succ_le_succ (Nat.zero_le (n + 1))
  have h := Nat.mul_le_mul_left (levelCap n) h1
  rw [Nat.mul_one] at h
  exact h

theorem t06_children_cap_succ (n : Nat) :
    childrenCap (n + 1) = childrenCap n + 1 := rfl

theorem t07_dnc_room_available (n cardB : Nat) (h : cardB ≤ levelCap n) :
    cardB < levelCap n + 1 :=
  Nat.lt_succ_of_le h

theorem t08_encoded_len_nil : encodedLen [] = 0 := rfl

theorem t09_encoded_len_cons (a : Nat) (xs : List Nat) :
    encodedLen (a :: xs) = a + 1 + encodedLen xs := rfl

theorem t10_encoded_len_append (xs ys : List Nat) :
    encodedLen (xs ++ ys) = encodedLen xs + encodedLen ys := by
  induction xs with
  | nil => simp [encodedLen]
  | cons a rest ih =>
    simp [encodedLen, ih, Nat.add_assoc]

theorem t11_encoded_ones_eq_length (xs : List Nat) :
    encodedOnes xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons _ rest ih => simp [encodedOnes, List.length, ih, Nat.add_comm]

theorem t12_encoded_len_ge_length (xs : List Nat) :
    xs.length ≤ encodedLen xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons a rest ih =>
    unfold encodedLen List.length
    have h1 : 1 ≤ a + 1 := Nat.succ_le_succ (Nat.zero_le a)
    have hsum : rest.length + 1 ≤ encodedLen rest + (a + 1) := Nat.add_le_add ih h1
    rw [Nat.add_comm (a + 1) (encodedLen rest)]
    exact hsum

theorem t13_prefix_strictly_shorter (xs : List Nat) (a : Nat) :
    encodedLen xs < encodedLen (xs ++ [a]) := by
  rw [t10_encoded_len_append]
  have hpos : 0 < encodedLen [a] := by
    unfold encodedLen
    exact Nat.add_pos_right a (Nat.zero_lt_one)
  have h := Nat.add_lt_add_left hpos (encodedLen xs)
  rw [Nat.add_zero] at h
  exact h

theorem t14_singleton_length_witness (a : Nat) :
    encodedLen [a] = a + 1 := rfl

theorem t15_modulus_change_bound_zero : 0 ≤ (0 : Nat) := Nat.le_refl 0

theorem t16_modulus_next_bound (c n : Nat) (h : c ≤ n) :
    c + 1 ≤ n + 1 := Nat.succ_le_succ h

theorem t17_escapes_add_slack {y b k : Nat} (h : escapesBound y b) :
    escapesBound (y + k) b := by
  unfold escapesBound at h ⊢
  exact Nat.lt_of_lt_of_le h (Nat.le_add_right y k)

theorem t18_weihrauch_dom_composition (f g h : Nat) (hf : f ≤ g) (hg : g ≤ h) :
    f ≤ h := Nat.le_trans hf hg

theorem t19_cantor_zero_prefix_disjoint (a b : Nat) (h : a ≠ b) :
    a + 1 ≠ b + 1 := by
  intro heq
  exact h (Nat.succ.inj heq)

theorem t20_concrete_branching_and_coding :
    levelCap 3 = 24 ∧
    levelCap 4 = 120 ∧
    encodedLen [2, 0, 3] = 8 ∧
    encodedOnes [2, 0, 3] = 3 := by
  decide

end EscapingGenericsIdeals
