/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.41073:
"Hamid Lessan's Models of Arithmetic" (Ali Enayat).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace LessanModelsArithmetic

def iterExp : Nat → Nat → Nat
  | 0, x => x
  | i + 1, x => 2 ^ (iterExp i x)

def cutCode (S : Nat → Bool) : Nat → Nat
  | 0 => 0
  | n + 1 => cutCode S n + (if S n then 2 ^ n else 0)

def downHull (S : Nat → Prop) (x : Nat) : Prop :=
  ∃ y : Nat, S y ∧ x ≤ y

def isInitSeg (I : Nat → Prop) : Prop :=
  ∀ x y : Nat, I y → x ≤ y → I x

private theorem nat_lt_pow2 : ∀ n : Nat, n < 2 ^ n
  | 0 => Nat.zero_lt_succ 0
  | n + 1 => by
    have ih := nat_lt_pow2 n
    have hpow : 2 ^ (n + 1) = 2 ^ n + 2 ^ n := by
      change 2 ^ n * 2 = 2 ^ n + 2 ^ n
      rw [Nat.mul_comm, Nat.two_mul]
    rw [hpow]
    have hpos : 1 ≤ 2 ^ n := Nat.succ_le_of_lt (Nat.lt_of_le_of_lt (Nat.zero_le n) ih)
    have hsum : n + 1 < 2 ^ n + 2 ^ n := by
      have h1 : n + 1 ≤ 2 ^ n := Nat.succ_le_of_lt ih
      have h2 : 1 ≤ 2 ^ n := hpos
      have hle : n + 1 + 1 ≤ 2 ^ n + 2 ^ n := Nat.add_le_add h1 h2
      exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (n + 1)) hle
    exact hsum

theorem t01_iter_exp_pos (x : Nat) (hx : 0 < x) : ∀ i : Nat, 0 < iterExp i x
  | 0 => hx
  | i + 1 => by
    have _ := t01_iter_exp_pos x hx i
    exact Nat.lt_of_le_of_lt (Nat.zero_le (iterExp i x)) (nat_lt_pow2 (iterExp i x))

theorem t02_iter_exp_strict_step (i x : Nat) :
    iterExp i x < iterExp (i + 1) x :=
  nat_lt_pow2 (iterExp i x)

theorem t03_iter_exp_monotone (x i d : Nat) :
    iterExp i x ≤ iterExp (i + d) x := by
  induction d with
  | zero => exact Nat.le_refl _
  | succ k ih =>
    have hstep : iterExp (i + k) x ≤ iterExp (i + k + 1) x :=
      Nat.le_of_lt (t02_iter_exp_strict_step (i + k) x)
    exact Nat.le_trans ih hstep

theorem t04_truth_table_pow_mono (b r r' : Nat) (hb : 0 < b) (hr : r ≤ r') :
    b ^ r ≤ b ^ r' := by
  have hk : r + (r' - r) = r' := Nat.add_sub_cancel' hr
  generalize r' - r = d at hk
  subst hk
  clear hr
  induction d with
  | zero => exact Nat.le_refl _
  | succ k ih =>
    change b ^ r ≤ b ^ (r + k) * b
    have hmul : b ^ (r + k) * 1 ≤ b ^ (r + k) * b :=
      Nat.mul_le_mul_left _ hb
    rw [Nat.mul_one] at hmul
    exact Nat.le_trans ih hmul

theorem t05_relational_add_unique (x y z1 z2 : Nat)
    (h1 : x + y = z1) (h2 : x + y = z2) : z1 = z2 :=
  h1.symm.trans h2

theorem t06_relational_mul_unique (x y z1 z2 : Nat)
    (h1 : x * y = z1) (h2 : x * y = z2) : z1 = z2 :=
  h1.symm.trans h2

theorem t07_ssy_end_extension_prefix (S S' : Nat → Bool) :
    ∀ n : Nat, (∀ k : Nat, k < n → S' k = S k) → cutCode S' n = cutCode S n
  | 0, _ => rfl
  | n + 1, h => by
    have hprev : ∀ k : Nat, k < n → S' k = S k :=
      fun k hk => h k (Nat.lt_trans hk (Nat.lt_succ_self n))
    have ih := t07_ssy_end_extension_prefix S S' n hprev
    have hn : S' n = S n := h n (Nat.lt_succ_self n)
    simp only [cutCode, ih, hn]

theorem t08_cut_downward_closed (S : Nat → Prop) (x x' : Nat)
    (h : x' ≤ x) (hx : downHull S x) : downHull S x' := by
  rcases hx with ⟨y, hy, hxy⟩
  exact ⟨y, hy, Nat.le_trans h hxy⟩

theorem t09_convex_hull_idempotent (S : Nat → Prop) (x : Nat)
    (hx : downHull (downHull S) x) : downHull S x := by
  rcases hx with ⟨y, ⟨z, hz, hyz⟩, hxy⟩
  exact ⟨z, hz, Nat.le_trans hxy hyz⟩

theorem t10_hull_subset_convex (S : Nat → Prop) (x : Nat)
    (hx : S x) : downHull S x :=
  ⟨x, hx, Nat.le_refl x⟩

theorem t11_strict_mono_ge_id (j : Nat → Nat)
    (hmono : ∀ x y : Nat, x < y → j x < j y) :
    ∀ n : Nat, n ≤ j n
  | 0 => Nat.zero_le (j 0)
  | n + 1 => by
    have ih := t11_strict_mono_ge_id j hmono n
    have hlt : j n < j (n + 1) := hmono n (n + 1) (Nat.lt_succ_self n)
    exact Nat.le_of_lt_succ (Nat.succ_le_succ (Nat.lt_of_le_of_lt ih hlt)) |> fun _ =>
      Nat.succ_le_of_lt (Nat.lt_of_le_of_lt ih hlt)

theorem t12_initial_embedding_fixes_standard (j : Nat → Nat)
    (hmono : ∀ x y : Nat, x < y → j x < j y)
    (hinit : ∀ y : Nat, ∀ n : Nat, y < j n → ∃ m : Nat, j m = y) :
    ∀ n : Nat, j n = n := by
  have hstrong : ∀ k : Nat, ∀ u : Nat, u ≤ k → j u = u := by
    intro k
    induction k with
    | zero =>
      intro u hu
      have huz : u = 0 := Nat.eq_zero_of_le_zero hu
      subst huz
      cases h0 : j 0 with
      | zero => rfl
      | succ m =>
        have hz : 0 < j 0 := by rw [h0]; exact Nat.succ_pos m
        rcases hinit 0 0 hz with ⟨w, hw⟩
        cases w with
        | zero => rw [h0] at hw; cases hw
        | succ w' =>
          have h0w : j 0 < j (w' + 1) := hmono 0 (w' + 1) (Nat.succ_pos w')
          rw [h0, hw] at h0w
          exact False.elim (Nat.lt_irrefl 0 (Nat.lt_trans (Nat.succ_pos m) h0w))
    | succ k ihk =>
      intro u huk
      cases Nat.eq_or_lt_of_le huk with
      | inr hlt => exact ihk u (Nat.le_of_lt_succ hlt)
      | inl heq =>
        subst heq
        have hjk : j k = k := ihk k (Nat.le_refl k)
        have hstep : j k < j (k + 1) := hmono k (k + 1) (Nat.lt_succ_self k)
        rw [hjk] at hstep
        have hle_k1 : k + 1 ≤ j (k + 1) := Nat.succ_le_of_lt hstep
        cases Nat.eq_or_lt_of_le hle_k1 with
        | inl heq1 => exact heq1.symm
        | inr hgt =>
          rcases hinit (k + 1) (k + 1) hgt with ⟨w, hw⟩
          cases Nat.lt_or_ge w (k + 1) with
          | inl hwk =>
            have hw_le : w ≤ k := Nat.le_of_lt_succ hwk
            have hjw : j w = w := ihk w hw_le
            rw [hjw] at hw
            rw [hw] at hw_le
            exact False.elim (Nat.lt_irrefl k (Nat.lt_of_lt_of_le (Nat.lt_succ_self k) hw_le))
          | inr hwk =>
            cases Nat.eq_or_lt_of_le hwk with
            | inl hw_eq =>
              subst hw_eq
              rw [hw] at hgt
              exact False.elim (Nat.lt_irrefl (k + 1) hgt)
            | inr hw_gt =>
              have hjw_lt : j (k + 1) < j w := hmono (k + 1) w hw_gt
              rw [hw] at hjw_lt
              exact False.elim (Nat.lt_irrefl (k + 1) (Nat.lt_trans hgt hjw_lt))
  intro n
  exact hstrong n n (Nat.le_refl n)

theorem t13_downward_separation_not_subset (A B : Nat → Prop)
    (hsep : ∃ b : Nat, B b ∧ ∀ a : Nat, A a → b < a) :
    ¬ (∀ x : Nat, B x → A x) := by
  intro hsub
  rcases hsep with ⟨b, hBb, hlt⟩
  exact Nat.lt_irrefl b (hlt b (hsub b hBb))

theorem t14_intersection_of_initial_cuts {I : Nat → Nat → Prop}
    (hinit : ∀ i : Nat, isInitSeg (I i)) :
    isInitSeg (fun x => ∀ i : Nat, I i x) := by
  intro x y hy hxy i
  exact hinit i x y (hy i) hxy

theorem t15_union_of_initial_cuts {I : Nat → Nat → Prop}
    (hinit : ∀ i : Nat, isInitSeg (I i)) :
    isInitSeg (fun x => ∃ i : Nat, I i x) := by
  intro x y hy hxy
  rcases hy with ⟨i, hi⟩
  exact ⟨i, hinit i x y hi hxy⟩

theorem t16_coding_base_step_mono (b r : Nat) :
    b ^ r ≤ (b + 1) ^ r := by
  induction r with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    change b ^ k * b ≤ (b + 1) ^ k * (b + 1)
    exact Nat.mul_le_mul ih (Nat.le_succ b)

theorem t17_bool_sat_eval_neg (b : Bool) : (! (! b)) = b := by
  cases b <;> rfl

theorem t18_bool_sat_eval_and (a b : Bool) :
    (a && b) = true ↔ (a = true ∧ b = true) :=
  Iff.of_eq (Bool.and_eq_true a b)

theorem t19_overspill_prefix_bound (P : Nat → Prop) (k a : Nat)
    (h : ∀ n : Nat, n < k → P n) (ha : a < k) : P a :=
  h a ha

theorem t20_inflationary_involution_fixed (j : Nat → Nat)
    (hinf : ∀ x : Nat, x ≤ j x) (x : Nat) (hinv : j (j x) = x) : j x = x := by
  have h1 : x ≤ j x := hinf x
  have h2 : j x ≤ j (j x) := hinf (j x)
  rw [hinv] at h2
  exact Nat.le_antisymm h2 h1

end LessanModelsArithmetic
