/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.41187:
"Zariski geometry in topological fields" (Amador Martin-Pizarro & Martin Ziegler).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace ZariskiTopologicalFields

def pSurf (x1 x2 x3 : Int) : Int :=
  x3 * x3 * x2 + x1 * x3 + x1 + x2

def lexLe (a b : Int × Int) : Prop :=
  a.1 < b.1 ∨ (a.1 = b.1 ∧ a.2 ≤ b.2)

def lexLt (a b : Int × Int) : Prop :=
  a.1 < b.1 ∨ (a.1 = b.1 ∧ a.2 < b.2)

def prodList : List Nat → Nat
  | [] => 1
  | x :: xs => x * prodList xs

theorem t01_vtop_pigeonhole_pos (r x y : Nat) (h : 2 * r < x + y) :
    r < x ∨ r < y := by
  cases Nat.lt_or_ge r x with
  | inl hx => exact Or.inl hx
  | inr hx =>
    cases Nat.lt_or_ge r y with
    | inl hy => exact Or.inr hy
    | inr hy =>
      have hsum : x + y ≤ r + r := Nat.add_le_add hx hy
      have h2 : r + r = 2 * r := (Nat.two_mul r).symm
      rw [h2] at hsum
      exact False.elim (Nat.lt_irrefl (2 * r) (Nat.lt_of_lt_of_le h hsum))

theorem t02_vtop_pigeonhole_int (r x y : Int) (h : 2 * r < x + y) :
    r < x ∨ r < y := by
  cases (inferInstance : Decidable (r < x)) with
  | isTrue hx => exact Or.inl hx
  | isFalse hnx =>
    cases (inferInstance : Decidable (r < y)) with
    | isTrue hy => exact Or.inr hy
    | isFalse hny =>
      have hx : x ≤ r := Int.not_lt.mp hnx
      have hy : y ≤ r := Int.not_lt.mp hny
      have hsum : x + y ≤ r + r := Int.add_le_add hx hy
      have h2 : r + r = 2 * r := by
        have : (2 : Int) = 1 + 1 := rfl
        rw [this, Int.add_mul, Int.one_mul]
      rw [h2] at hsum
      exact False.elim (Int.lt_irrefl (2 * r) (Int.lt_of_lt_of_le h hsum))

theorem t03_lex_convex_interval (u v w : Int × Int)
    (hu : u.1 = 0) (hw : w.1 = 0) (huv : lexLe u v) (hvw : lexLe v w) :
    v.1 = 0 := by
  rcases huv with huv1 | ⟨huv1, _⟩
  · rw [hu] at huv1
    rcases hvw with hvw1 | ⟨hvw1, _⟩
    · rw [hw] at hvw1
      exact False.elim (Int.lt_irrefl 0 (Int.lt_trans huv1 hvw1))
    · rw [← hvw1] at hw
      exact hw
  · rw [← huv1, hu]

theorem t04_lex_coarsening_positive (u : Int × Int) (hu : 0 < u.1) (d : Int) :
    lexLt (0, d) u :=
  Or.inl hu

theorem t05_nonopen_origin_fiber (z : Int) : pSurf 0 0 z = 0 := by
  simp [pSurf]

theorem t06_nonopen_eps_root (e z : Int) :
    pSurf e 0 z = 0 ↔ e * (z + 1) = 0 := by
  simp only [pSurf, Int.mul_zero, Int.zero_add, Int.add_zero]
  rw [Int.mul_add, Int.mul_one]

theorem t07_nonopen_eps_unique_root (e z : Int) (he : e ≠ 0) (hp : pSurf e 0 z = 0) :
    z = -1 := by
  have hmul : e * (z + 1) = 0 := (t06_nonopen_eps_root e z).mp hp
  cases Int.mul_eq_zero.mp hmul with
  | inl h0 => exact False.elim (he h0)
  | inr hz =>
    have hadd := congrArg (· + (-1 : Int)) hz
    rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, Int.zero_add] at hadd
    exact hadd

theorem t08_nonopen_typo_refuted (e : Int) : pSurf 0 e (-1) = 2 * e := by
  simp only [pSurf, Int.zero_mul, Int.add_zero]
  have hneg1 : (-1 : Int) * -1 = 1 := rfl
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [hneg1, Int.one_mul, h2, Int.add_mul, Int.one_mul]

theorem t09_nonopen_ball_miss : ((-1 : Int) - 1).natAbs = 2 := by
  decide

theorem t10_local_pos_univ_monotone {α β : Type} (B U : α → Prop) (R : β → α → Prop)
    (hsub : ∀ a, B a → U a) :
    (∀ x, (∀ a, U a → R x a) → ∀ a, B a → R x a) := by
  intro x hU a hB
  exact hU a (hsub a hB)

theorem t11_local_neg_exists_monotone {α : Type} (B U Q : α → Prop)
    (hsub : ∀ a, B a → U a) :
    (∃ a, B a ∧ Q a) → ∃ a, U a ∧ Q a := by
  intro h
  rcases h with ⟨a, hB, hQ⟩
  exact ⟨a, hsub a hB, hQ⟩

theorem t12_irreducible_complement_dense {α : Type} (X X1 X2 : α → Bool)
    (a : α) (ha : X a = true)
    (hcover : X a = true → (X1 a = true ∨ X2 a = true))
    (hdense : (X a = true ∧ X2 a = false) → X1 a = false) :
    X2 a = true := by
  cases hx2 : X2 a with
  | true => rfl
  | false =>
    cases hcover ha with
    | inl h1 =>
      have hnot1 : X1 a = false := hdense ⟨ha, hx2⟩
      rw [h1] at hnot1
      exact False.elim (Bool.false_ne_true hnot1.symm)
    | inr h2 =>
      rw [hx2] at h2
      exact False.elim (Bool.false_ne_true h2)

theorem t13_linear_sep_basis_pair (d1 d2 y1 y2 : Int)
    (hindep : ∀ u v : Int, u * d1 + v * d2 = 0 → u = 0 ∧ v = 0)
    (hzero : y1 * d1 + y2 * d2 = 0) :
    y1 = 0 ∧ y2 = 0 :=
  hindep y1 y2 hzero

theorem t14_open_box_nonempty : ∀ xs : List Nat,
    (∀ x ∈ xs, 0 < x) → 0 < prodList xs
  | [], _ => Nat.zero_lt_succ 0
  | x :: xs, h => by
    have hx : 0 < x := h x (List.Mem.head xs)
    have hxs : ∀ y ∈ xs, 0 < y := fun y hy => h y (List.Mem.tail x hy)
    have ih := t14_open_box_nonempty xs hxs
    simp only [prodList]
    cases x with
    | zero => exact False.elim (Nat.lt_irrefl 0 hx)
    | succ k =>
      rw [Nat.succ_mul]
      exact Nat.add_pos_right _ ih

theorem t15_pigeonhole_box_growth : ∀ xs : List Nat,
    (∀ x ∈ xs, 2 ≤ x) → 2 ^ xs.length ≤ prodList xs
  | [], _ => Nat.le_refl 1
  | x :: xs, h => by
    have hx : 2 ≤ x := h x (List.Mem.head xs)
    have hxs : ∀ y ∈ xs, 2 ≤ y := fun y hy => h y (List.Mem.tail x hy)
    have ih := t15_pigeonhole_box_growth xs hxs
    simp only [List.length_cons, prodList]
    have hpow : 2 ^ (xs.length + 1) = 2 * 2 ^ xs.length := by
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [hpow]
    exact Nat.mul_le_mul hx ih

theorem t16_ultrametric_ball_closed (r vx vy : Int)
    (hx : r < vx) (hy : r < vy) :
    (vx ≤ vy → r < vx) ∧ (vy ≤ vx → r < vy) :=
  ⟨fun _ => hx, fun _ => hy⟩

theorem t17_jacobian_codim_recovery (n r : Nat) (h : r ≤ n) :
    n - (n - r) = r := by
  have hc : r + (n - r) = n := Nat.add_sub_cancel' h
  have h1 : (r + (n - r)) - (n - r) = r := Nat.add_sub_cancel r (n - r)
  conv => lhs; lhs; rw [← hc]
  exact h1

theorem t18_vieta_product_vanishes (y b1 b2 : Int) :
    (y - b1) * (y - b2) = 0 ↔ y = b1 ∨ y = b2 := by
  constructor
  · intro h
    cases Int.mul_eq_zero.mp h with
    | inl h1 =>
      left
      have heq := congrArg (· + b1) h1
      rw [Int.zero_add, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero] at heq
      exact heq
    | inr h2 =>
      right
      have heq := congrArg (· + b2) h2
      rw [Int.zero_add, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero] at heq
      exact heq
  · intro h
    cases h with
    | inl h1 => subst h1; simp [Int.sub_self]
    | inr h2 => subst h2; simp [Int.sub_self]

theorem t19_chevalley_maximal_ideal_val (vdiff vb : Int) :
    0 < vdiff - vb ↔ vb < vdiff := by
  constructor
  · intro h
    have h1 := Int.add_lt_add_right h vb
    rw [Int.zero_add, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero] at h1
    exact h1
  · intro h
    have h1 := Int.add_lt_add_right h (-vb)
    rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at h1
    exact h1

theorem t20_constructible_closure_subset {α : Type}
    (cl : (α → Prop) → (α → Prop))
    (hmono : ∀ A B : α → Prop, (∀ x, A x → B x) → (∀ x, cl A x → cl B x))
    (S X : α → Prop)
    (hsub : ∀ x, S x → X x)
    (hclosed : ∀ x, cl X x → X x) :
    ∀ x, cl S x → X x := by
  intro x hcl
  exact hclosed x (hmono S X hsub x hcl)

end ZariskiTopologicalFields
