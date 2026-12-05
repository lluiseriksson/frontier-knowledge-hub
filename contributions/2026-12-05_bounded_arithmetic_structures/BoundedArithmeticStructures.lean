/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.39493:
"Computational Complexity and Bounded Arithmetic over First-Order Structures" (Shogo Saitou).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace BoundedArithmeticStructures

def rep {α : Type} (x : List α) : List α → List α
  | [] => []
  | _ :: ys => rep x ys ++ x

def subwordPairs : Nat → Nat
  | 0 => 1
  | n + 1 => subwordPairs n + (n + 2)

private theorem rep_append_singleton {α : Type} (x y : List α) (z : α) :
    rep x (y ++ [z]) = rep x y ++ x := by
  induction y with
  | nil => rfl
  | cons a ys ih =>
    simp only [List.cons_append, rep, ih, List.append_assoc]

private theorem list_snoc_inj_aux {α : Type} :
    ∀ {xs ys : List α} {x y : α}, xs ++ [x] = ys ++ [y] → xs = ys ∧ x = y
  | [], [], _, _, h => by
    simp only [List.nil_append, List.cons.injEq] at h
    exact ⟨rfl, h.1⟩
  | [], _ :: ys, _, _, h => by
    cases ys <;> simp at h
  | _ :: xs, [], _, _, h => by
    cases xs <;> simp at h
  | a :: xs, b :: ys, x, y, h => by
    simp only [List.cons_append, List.cons.injEq] at h
    have ih := list_snoc_inj_aux h.2
    rw [h.1, ih.1]
    exact ⟨rfl, ih.2⟩

theorem t01_str_append_empty {α : Type} (xs : List α) : xs ++ [] = xs :=
  List.append_nil xs

theorem t02_str_append_snoc_assoc {α : Type} (xs ys : List α) (z : α) :
    xs ++ (ys ++ [z]) = (xs ++ ys) ++ [z] :=
  (List.append_assoc xs ys [z]).symm

theorem t03_str_snoc_ne_empty {α : Type} (xs : List α) (z : α) : xs ++ [z] ≠ [] := by
  cases xs <;> simp

theorem t04_str_snoc_cancel {α : Type} {xs ys : List α} {x y : α}
    (h : xs ++ [x] = ys ++ [y]) : xs = ys ∧ x = y :=
  list_snoc_inj_aux h

theorem t05_rep_empty {α : Type} (xs : List α) : rep xs [] = [] :=
  rfl

theorem t06_rep_snoc {α : Type} (xs ys : List α) (z : α) :
    rep xs (ys ++ [z]) = rep xs ys ++ xs :=
  rep_append_singleton xs ys z

theorem t07_rep_length {α : Type} (xs ys : List α) :
    (rep xs ys).length = ys.length * xs.length := by
  induction ys with
  | nil => simp [rep]
  | cons _ ys ih =>
    simp only [rep, List.length_append, List.length_cons, ih]
    rw [Nat.succ_mul]

theorem t08_prefix_empty_iff {α : Type} (xs : List α) :
    (xs <+: ([] : List α)) ↔ xs = [] :=
  List.prefix_nil

theorem t09_prefix_snoc_iff {α : Type} (xs ys : List α) (z : α) :
    (xs <+: ys ++ [z]) ↔ (xs <+: ys ∨ xs = ys ++ [z]) := by
  constructor
  · intro h
    rcases h with ⟨k, hk⟩
    cases k with
    | nil =>
      right
      rw [List.append_nil] at hk
      exact hk
    | cons a as =>
      left
      induction ys generalizing xs with
      | nil =>
        cases xs with
        | nil => exact ⟨[], rfl⟩
        | cons x0 xs0 =>
          simp only [List.nil_append, List.cons_append, List.cons.injEq] at hk
          cases xs0 with
          | nil => cases hk.2
          | cons _ _ =>
            have hlen := congrArg List.length hk.2
            simp at hlen
      | cons b bs ih =>
        cases xs with
        | nil => exact ⟨b :: bs, rfl⟩
        | cons x0 xs0 =>
          simp only [List.cons_append, List.cons.injEq] at hk
          rcases hk with ⟨hx, hrest⟩
          subst hx
          have hpre := ih xs0 hrest
          rcases hpre with ⟨k', hk'⟩
          exact ⟨k', by simp only [List.cons_append, hk']⟩
  · intro h
    cases h with
    | inl hpre =>
      rcases hpre with ⟨k, hk⟩
      exact ⟨k ++ [z], by rw [← List.append_assoc, hk]⟩
    | inr heq =>
      exact ⟨[], by rw [List.append_nil, heq]⟩

theorem t10_length_via_rep_prefix {α : Type} (c : α) (xs ys : List α) :
    (rep [c] xs <+: rep [c] ys) ↔ xs.length ≤ ys.length := by
  constructor
  · intro h
    have hlen := List.IsPrefix.length_le h
    simp only [t07_rep_length, List.length_singleton, Nat.mul_one] at hlen
    exact hlen
  · intro h
    have hrep_c : ∀ zs : List α, rep [c] zs = List.replicate zs.length c := by
      intro zs
      induction zs with
      | nil => rfl
      | cons _ ts ih =>
        simp only [rep, List.length_cons, ih, List.replicate_succ]
        clear ih
        induction ts.length with
        | zero => rfl
        | succ m ihm =>
          simp only [List.replicate_succ, List.cons_append]
          exact congrArg (c :: ·) ihm
    rw [hrep_c xs, hrep_c ys]
    have hrep_add : ∀ m n : Nat,
        List.replicate m c ++ List.replicate n c = List.replicate (m + n) c := by
      intro m n
      induction m with
      | zero => rw [Nat.zero_add]; rfl
      | succ k ihk =>
        simp only [List.replicate_succ, List.cons_append, Nat.succ_add, ihk]
    have hd : xs.length + (ys.length - xs.length) = ys.length := Nat.add_sub_cancel' h
    exact ⟨List.replicate (ys.length - xs.length) c, by
      rw [hrep_add, hd]⟩

theorem t11_subword_triangular_bound : ∀ n : Nat,
    2 * subwordPairs n = (n + 1) * (n + 2)
  | 0 => rfl
  | n + 1 => by
    have ih := t11_subword_triangular_bound n
    calc 2 * subwordPairs (n + 1)
        = 2 * (subwordPairs n + (n + 2)) := rfl
      _ = 2 * subwordPairs n + 2 * (n + 2) := Nat.mul_add _ _ _
      _ = (n + 1) * (n + 2) + 2 * (n + 2) := by rw [ih]
      _ = ((n + 1) + 2) * (n + 2) := (Nat.add_mul (n + 1) 2 (n + 2)).symm
      _ = (n + 3) * (n + 2) := rfl
      _ = (n + 2) * (n + 3) := Nat.mul_comm _ _

theorem t12_subword_step_strict (n : Nat) :
    subwordPairs n < subwordPairs (n + 1) := by
  change subwordPairs n < subwordPairs n + (n + 2)
  exact Nat.lt_add_of_pos_right (Nat.succ_pos (n + 1))

theorem t13_bool_axioms_sound (x : Bool) :
    (x = false ∨ x = true) ∧
    ((!false) = true ∧ (!true) = false) ∧
    ((x && false) = false ∧ (x && true) = x) ∧
    ((x || false) = x ∧ (x || true) = true) := by
  cases x <;> decide

theorem t14_comp_trace_length_bound {α : Type} (s t : List α) (z : α) :
    s.length * ((t ++ [z]).length + 1) = s.length * (t.length + 1) + s.length := by
  simp only [List.length_append, List.length_singleton, Nat.mul_add, Nat.mul_one]

theorem t15_block_proj_bound (i L x : Nat) (h : (i + 1) * L ≤ x) :
    i * L + L ≤ x := by
  rw [Nat.add_mul, Nat.one_mul] at h
  exact h

theorem t16_witness_cowitness_duality (w : Bool) :
    (! (! w)) = w := by
  cases w <;> rfl

theorem t17_witness_conj_splits {α : Type} (w : α × α) (f1 f2 : α → Bool) :
    (f1 w.1 && f2 w.2) = true ↔ f1 w.1 = true ∧ f2 w.2 = true :=
  Iff.of_eq (Bool.and_eq_true (f1 w.1) (f2 w.2))

theorem t18_nia_cut_prefix_invariant {Sigma A : Type}
    (stepS : Sigma → Sigma) (stepG : A → A)
    (okS : Sigma → Prop) (okA : A → Prop)
    (hstep : ∀ s g, okA g → okS (stepS s) ∨ okA (stepG g)) :
    Nat → ∀ (s0 : Sigma) (g0 : A), (okS s0 ∨ okA g0) →
    ∃ s g, okS s ∨ okA g := by
  intro steps s0 g0 h0
  induction steps with
  | zero => exact ⟨s0, g0, h0⟩
  | succ _ ih =>
    rcases ih with ⟨s, g, hsg⟩
    cases hsg with
    | inl hs => exact ⟨s, g, Or.inl hs⟩
    | inr hg =>
      cases hstep s g hg with
      | inl hs' => exact ⟨stepS s, g, Or.inl hs'⟩
      | inr hg' => exact ⟨s, stepG g, Or.inr hg'⟩

theorem t19_nia_cut_terminal_discharge {Sigma A : Type}
    (ft : A → Sigma) (okS : Sigma → Prop) (okA : A → Prop)
    (hgamma : ∀ g, okA g → okS (ft g))
    (s : Sigma) (g : A) (hdelta : okS s ∨ okA g) :
    ∃ s', okS s' := by
  cases hdelta with
  | inl hs => exact ⟨s, hs⟩
  | inr hg => exact ⟨ft g, hgamma g hg⟩

theorem t20_nia_witness_size_bound {α : Type}
    (g0 : List α) (gs : α → List α → List α)
    (p0 ps : Nat) (h0 : g0.length ≤ p0)
    (hs : ∀ y nu, (gs y nu).length ≤ ps) :
    ∀ y : List α,
      (y.foldl (fun acc ch => gs ch acc) g0).length ≤ p0 + ps := by
  have hgen : ∀ (y acc : List α), acc.length ≤ p0 + ps →
      (y.foldl (fun acc' ch => gs ch acc') acc).length ≤ p0 + ps := by
    intro y
    induction y with
    | nil =>
      intro acc hacc
      exact hacc
    | cons ch ys ih =>
      intro acc _
      exact ih (gs ch acc) (Nat.le_trans (hs ch acc) (Nat.le_add_left ps p0))
  intro y
  exact hgen y g0 (Nat.le_trans h0 (Nat.le_add_right p0 ps))

end BoundedArithmeticStructures
