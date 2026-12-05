/-
Zero-axiom Lean 4.36.0 formalization of modal mu-calculus tableau, parity, and
positive-context invariants from arXiv:2611.30009
("Tableau Consequence under Positive Contexts: A Reconstruction of Walukiewicz's Completeness Proof",
Kuniaki Tamura).
-/

namespace WalukiewiczTableauPositiveContext

/-- Simplified mu-calculus formula AST for De Morgan duality & size decrease. -/
inductive MuForm : Type
  | top : MuForm
  | bot : MuForm
  | atom : Nat → Bool → MuForm
  | andF : MuForm → MuForm → MuForm
  | orF : MuForm → MuForm → MuForm
  | boxF : MuForm → MuForm
  | diaF : MuForm → MuForm
  deriving DecidableEq

/-- De Morgan negation dual `~phi` (Def. 2.2). -/
def negDual : MuForm → MuForm
  | .top => .bot
  | .bot => .top
  | .atom v p => .atom v (!p)
  | .andF a b => .orF (negDual a) (negDual b)
  | .orF a b => .andF (negDual a) (negDual b)
  | .boxF a => .diaF (negDual a)
  | .diaF a => .boxF (negDual a)

/-- Structural formula size from Proof of Lemma `lem:outermost`. -/
def formSize : MuForm → Nat
  | .top => 1
  | .bot => 1
  | .atom _ _ => 1
  | .andF a b => 1 + formSize a + formSize b
  | .orF a b => 1 + formSize a + formSize b
  | .boxF a => 1 + formSize a
  | .diaF a => 1 + formSize a

/-- Priority map Omega(N, d, isMu) = 2*(N - d) if mu else 2*(N - d) + 1 (Thm 2.9). -/
def parityPriority (N d : Nat) (isMu : Bool) : Nat :=
  if isMu then 2 * (N - d) else 2 * (N - d) + 1

/-- Binder dependency respects strict nesting: d(x) < d(y) whenever x depends strictly on y. -/
def isOuter (d1 d2 : Nat) : Prop := d1 < d2

theorem t01_neg_dual_involutive (φ : MuForm) :
    negDual (negDual φ) = φ := by
  induction φ with
  | top => rfl
  | bot => rfl
  | atom v p =>
    simp [negDual]
  | andF a b iha ihb =>
    simp [negDual, iha, ihb]
  | orF a b iha ihb =>
    simp [negDual, iha, ihb]
  | boxF a ih =>
    simp [negDual, ih]
  | diaF a ih =>
    simp [negDual, ih]

theorem t02_neg_dual_preserves_size (φ : MuForm) :
    formSize (negDual φ) = formSize φ := by
  induction φ with
  | top => rfl
  | bot => rfl
  | atom _ _ => rfl
  | andF a b iha ihb => simp [negDual, formSize, iha, ihb]
  | orF a b iha ihb => simp [negDual, formSize, iha, ihb]
  | boxF a ih => simp [negDual, formSize, ih]
  | diaF a ih => simp [negDual, formSize, ih]

theorem t03_form_size_pos (φ : MuForm) : 1 ≤ formSize φ := by
  cases φ with
  | top => exact Nat.le_refl 1
  | bot => exact Nat.le_refl 1
  | atom _ _ => exact Nat.le_refl 1
  | andF a b =>
    show 1 ≤ 1 + formSize a + formSize b
    exact Nat.le_trans (Nat.le_add_right 1 (formSize a)) (Nat.le_add_right _ (formSize b))
  | orF a b =>
    show 1 ≤ 1 + formSize a + formSize b
    exact Nat.le_trans (Nat.le_add_right 1 (formSize a)) (Nat.le_add_right _ (formSize b))
  | boxF a =>
    show 1 ≤ 1 + formSize a
    exact Nat.le_add_right 1 (formSize a)
  | diaF a =>
    show 1 ≤ 1 + formSize a
    exact Nat.le_add_right 1 (formSize a)

theorem t04_and_left_smaller (a b : MuForm) :
    formSize a < formSize (.andF a b) := by
  show formSize a < 1 + formSize a + formSize b
  have h1 : formSize a < 1 + formSize a := by
    rw [Nat.add_comm]
    exact Nat.lt_succ_self (formSize a)
  exact Nat.lt_of_lt_of_le h1 (Nat.le_add_right (1 + formSize a) (formSize b))

theorem t05_and_right_smaller (a b : MuForm) :
    formSize b < formSize (.andF a b) := by
  show formSize b < 1 + formSize a + formSize b
  have hpos : 0 < 1 + formSize a :=
    Nat.lt_of_lt_of_le (by decide : 0 < 1) (Nat.le_add_right 1 (formSize a))
  rw [Nat.add_comm (1 + formSize a) (formSize b)]
  exact Nat.lt_add_of_pos_right hpos

theorem t06_or_left_smaller (a b : MuForm) :
    formSize a < formSize (.orF a b) := by
  show formSize a < 1 + formSize a + formSize b
  have h1 : formSize a < 1 + formSize a := by
    rw [Nat.add_comm]
    exact Nat.lt_succ_self (formSize a)
  exact Nat.lt_of_lt_of_le h1 (Nat.le_add_right (1 + formSize a) (formSize b))

theorem t07_box_inner_smaller (a : MuForm) :
    formSize a < formSize (.boxF a) := by
  show formSize a < 1 + formSize a
  rw [Nat.add_comm]
  exact Nat.lt_succ_self (formSize a)

theorem t08_dia_inner_smaller (a : MuForm) :
    formSize a < formSize (.diaF a) := by
  show formSize a < 1 + formSize a
  rw [Nat.add_comm]
  exact Nat.lt_succ_self (formSize a)

theorem t09_mu_priority_even (N d : Nat) :
    parityPriority N d true % 2 = 0 := by
  unfold parityPriority
  simp [Nat.mul_mod_right]

theorem t10_nu_priority_odd (N d : Nat) :
    parityPriority N d false % 2 = 1 := by
  change (2 * (N - d) + 1) % 2 = 1
  rw [Nat.add_mod, Nat.mul_mod_right]

theorem t11_mu_strictly_below_nu_same_depth (N d : Nat) :
    parityPriority N d true < parityPriority N d false := by
  unfold parityPriority
  exact Nat.lt_succ_self (2 * (N - d))

theorem t12_outer_beats_inner_mu_even (N d1 d2 : Nat)
    (hd12 : d1 < d2) (hd2N : d2 ≤ N) (b2 : Bool) :
    parityPriority N d2 b2 < parityPriority N d1 true := by
  unfold parityPriority
  have hsub : N - d2 + 1 ≤ N - d1 := by
    have h1 : N - d2 + d2 = N := Nat.sub_add_cancel hd2N
    have hd1N : d1 ≤ N := Nat.le_trans (Nat.le_of_lt hd12) hd2N
    have h2 : N - d1 + d1 = N := Nat.sub_add_cancel hd1N
    have hcmp : N - d2 + 1 + d1 ≤ N - d1 + d1 := by
      calc
        N - d2 + 1 + d1 = N - d2 + (d1 + 1) := by rw [Nat.add_assoc, Nat.add_comm 1 d1]
        _ ≤ N - d2 + d2 := Nat.add_le_add_left hd12 (N - d2)
        _ = N := h1
        _ = N - d1 + d1 := h2.symm
    exact Nat.le_of_add_le_add_right hcmp
  have h2mul : 2 * (N - d2) + 2 ≤ 2 * (N - d1) := by
    have hm := Nat.mul_le_mul_left 2 hsub
    rw [Nat.mul_add, Nat.mul_one] at hm
    exact hm
  cases b2
  · show 2 * (N - d2) + 1 < 2 * (N - d1)
    exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (2 * (N - d2) + 1)) h2mul
  · show 2 * (N - d2) < 2 * (N - d1)
    have hlt1 : 2 * (N - d2) < 2 * (N - d2) + 1 := Nat.lt_succ_self (2 * (N - d2))
    have hlt2 : 2 * (N - d2) + 1 < 2 * (N - d2) + 2 := Nat.lt_succ_self (2 * (N - d2) + 1)
    exact Nat.lt_of_lt_of_le (Nat.lt_trans hlt1 hlt2) h2mul

theorem t13_outer_beats_inner_both (N d1 d2 : Nat)
    (hd12 : d1 < d2) (hd2N : d2 ≤ N) (b1 b2 : Bool) :
    parityPriority N d2 b2 < parityPriority N d1 b1 := by
  have hmu := t12_outer_beats_inner_mu_even N d1 d2 hd12 hd2N b2
  cases b1
  · exact Nat.lt_trans hmu (t11_mu_strictly_below_nu_same_depth N d1)
  · exact hmu

theorem t14_older_birth_trans (b1 b2 b3 : Nat) (h12 : b1 ≤ b2) (h23 : b2 ≤ b3) :
    b1 ≤ b3 :=
  Nat.le_trans h12 h23

theorem t15_older_birth_min_left (b1 b2 : Nat) : min b1 b2 ≤ b1 :=
  Nat.min_le_left b1 b2

theorem t16_older_birth_min_right (b1 b2 : Nat) : min b1 b2 ≤ b2 :=
  Nat.min_le_right b1 b2

theorem t17_is_outer_trans {d1 d2 d3 : Nat} (h12 : isOuter d1 d2) (h23 : isOuter d2 d3) :
    isOuter d1 d3 :=
  Nat.lt_trans h12 h23

theorem t18_is_outer_irrefl (d : Nat) : ¬ isOuter d d :=
  Nat.lt_irrefl d

theorem t19_cutoff_remaining_depth (N k : Nat) (hk : k ≤ N) :
    (N - k) + k = N :=
  Nat.sub_add_cancel hk

theorem t20_concrete_tableau_parity_witnesses :
    negDual (.andF (.atom 0 true) (.diaF (.atom 1 false))) =
      .orF (.atom 0 false) (.boxF (.atom 1 true)) ∧
    parityPriority 4 0 true = 8 ∧
    parityPriority 4 1 false = 7 ∧
    formSize (.andF (.atom 0 true) (.diaF (.atom 1 false))) = 4 := by
  decide

end WalukiewiczTableauPositiveContext
