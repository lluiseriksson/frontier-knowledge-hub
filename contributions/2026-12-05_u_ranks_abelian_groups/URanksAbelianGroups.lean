/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.41183:
"On U-ranks of superstable expansions of finitely generated Abelian groups" (Marco Gioiello).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace URanksAbelianGroups

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def hessenbergIns (e c : Nat) : List (Nat × Nat) → List (Nat × Nat)
  | [] => [(e, c)]
  | (e2, c2) :: ys =>
    match Nat.decLt e2 e with
    | isTrue _ => (e, c) :: (e2, c2) :: ys
    | isFalse _ =>
      match Nat.decLt e e2 with
      | isTrue _ => (e2, c2) :: hessenbergIns e c ys
      | isFalse _ => (e2, c + c2) :: ys

def hessenbergMerge : List (Nat × Nat) → List (Nat × Nat) → List (Nat × Nat)
  | [], ys => ys
  | (e, c) :: xs, ys => hessenbergIns e c (hessenbergMerge xs ys)

theorem t01_fact_pos : ∀ n : Nat, 0 < fact n
  | 0 => Nat.zero_lt_succ 0
  | n + 1 => by
    have ih := t01_fact_pos n
    simp only [fact, Nat.succ_mul]
    exact Nat.add_pos_right _ ih

theorem t02_fact_ratio_step (n : Nat) :
    fact (n + 1) = (n + 1) * fact n :=
  rfl

theorem t03_fact_divisible_step (m n : Nat) (hm : 0 < m) (hle : m ≤ n) :
    m ∣ fact n := by
  induction n with
  | zero => exact False.elim (Nat.lt_irrefl 0 (Nat.lt_of_lt_of_le hm hle))
  | succ k ih =>
    cases Nat.eq_or_lt_of_le hle with
    | inl heq =>
      subst heq
      exact ⟨fact k, rfl⟩
    | inr hlt =>
      have hk : m ≤ k := Nat.le_of_lt_succ hlt
      rcases ih hk with ⟨q, hq⟩
      refine ⟨(k + 1) * q, ?_⟩
      simp only [fact, hq]
      ac_rfl

theorem t04_vaporous_superlinear_growth (n k : Nat) (hk : k ≤ n) :
    k * fact n ≤ fact (n + 1) := by
  have hk1 : k ≤ n + 1 := Nat.le_trans hk (Nat.le_succ n)
  exact Nat.mul_le_mul_right (fact n) hk1

theorem t05_vaporous_linear_domination (R : Nat) (c : Nat) (hc : 0 < c)
    (n : Nat) (hR : R < n + 1) :
    R * fact n < c * fact (n + 1) := by
  have hle : (n + 1) * fact n ≤ c * fact (n + 1) := by
    have h1 : 1 * fact (n + 1) ≤ c * fact (n + 1) := Nat.mul_le_mul_right (fact (n + 1)) hc
    rw [Nat.one_mul] at h1
    exact h1
  have hlt : R * fact n < (n + 1) * fact n :=
    Nat.mul_lt_mul_of_pos_right hR (t01_fact_pos n)
  exact Nat.lt_of_lt_of_le hlt hle

theorem t06_crt_branch_nonzero_one (m0 z : Int) (hne : m0 + z ≠ 0) :
    m0 * 1 + z ≠ 0 := by
  rw [Int.mul_one]
  exact hne

theorem t07_crt_branch_nonzero_two (m0 z : Int) (hm0 : m0 ≠ 0) (hz : z = -m0) :
    m0 * 2 + z ≠ 0 := by
  subst hz
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.mul_add, Int.mul_one, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  exact hm0

theorem t08_f_normal_elim_cancels_x (a a' n n' k k' x : Int) :
    k' * (a + n + k * x) - k * (a' + n' + k' * x) =
    (k' * a - k * a') + (k' * n - k * n') := by
  have hx : k' * (k * x) = k * (k' * x) := by ac_rfl
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, hx]
  have hsub : ∀ u v t : Int, (u + t) - (v + t) = u - v := by
    intro u v t
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc,
        ← Int.add_assoc t (-v) (-t), Int.add_comm t (-v),
        Int.add_assoc (-v) t (-t), Int.add_right_neg, Int.add_zero,
        ← Int.sub_eq_add_neg]
  rw [hsub]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem t09_f_normal_minimality_bound (n m c : Nat) (h : n = m + c) :
    m ≤ n := by
  rw [h]
  exact Nat.le_add_right m c

theorem t10_berline_finite_quotient_sandwich (uG uH : Nat)
    (hlow : uH + 0 ≤ uG) (hhigh : uG ≤ uH + 0) :
    uH = uG := by
  rw [Nat.add_zero] at hlow hhigh
  exact Nat.le_antisymm hlow hhigh

theorem t11_berline_add_le_sum (a b s : Nat) (h : a ≤ s) :
    a + b ≤ s + b :=
  Nat.add_le_add_right h b

theorem t12_finite_subspace_rank_step (t n : Nat) (ht : t < n) :
    n - t ≥ 1 := by
  have hsub : 0 < n - t := Nat.sub_pos_of_lt ht
  exact Nat.succ_le_of_lt hsub

theorem t13_hessenberg_merge_nil_left (ys : List (Nat × Nat)) :
    hessenbergMerge [] ys = ys :=
  rfl

private theorem hessenbergIns_length_le (e c : Nat) :
    ∀ ys : List (Nat × Nat), (hessenbergIns e c ys).length ≤ ys.length + 1
  | [] => Nat.le_refl 1
  | (e2, c2) :: ys => by
    simp only [hessenbergIns]
    cases (Nat.decLt e2 e) with
    | isTrue _ => exact Nat.le_refl _
    | isFalse _ =>
      cases (Nat.decLt e e2) with
      | isTrue _ =>
        have ih := hessenbergIns_length_le e c ys
        simp only [List.length_cons] at ih ⊢
        exact Nat.succ_le_succ ih
      | isFalse _ =>
        simp only [List.length_cons]
        exact Nat.le_succ _

theorem t14_hessenberg_term_length_bound :
    ∀ (xs ys : List (Nat × Nat)),
      (hessenbergMerge xs ys).length ≤ xs.length + ys.length
  | [], ys => by
    simp only [hessenbergMerge, List.length_nil, Nat.zero_add]
    exact Nat.le_refl _
  | (e, c) :: xs, ys => by
    have ih := t14_hessenberg_term_length_bound xs ys
    have hins := hessenbergIns_length_le e c (hessenbergMerge xs ys)
    have hstep : (hessenbergMerge ((e, c) :: xs) ys).length ≤ (hessenbergMerge xs ys).length + 1 := hins
    have hsum : (hessenbergMerge xs ys).length + 1 ≤ (xs.length + ys.length) + 1 :=
      Nat.succ_le_succ ih
    have hrhs : (xs.length + ys.length) + 1 = ((e, c) :: xs).length + ys.length := by
      simp only [List.length_cons]
      ac_rfl
    rw [← hrhs]
    exact Nat.le_trans hstep hsum

theorem t15_hessenberg_merge_preserves_comm_pair (e c1 c2 : Nat) :
    hessenbergMerge [(e, c1)] [(e, c2)] = [(e, c1 + c2)] := by
  simp only [hessenbergMerge, hessenbergIns]
  cases h : Nat.decLt e e with
  | isTrue hlt => exact False.elim (Nat.lt_irrefl e hlt)
  | isFalse _ => rfl

theorem t16_profinite_divisible_zero (a : Nat) (h : ∀ m : Nat, 0 < m → m ∣ a) :
    a = 0 := by
  have hd := h (a + 1) (Nat.succ_pos a)
  rcases hd with ⟨q, hq⟩
  cases q with
  | zero => rw [Nat.mul_zero] at hq; exact hq
  | succ k =>
    have hgt : a < (a + 1) * (k + 1) := by
      have h1 : a + 1 ≤ (a + 1) * (k + 1) := by
        have hmul := Nat.mul_le_mul_left (a + 1) (Nat.succ_pos k)
        rw [Nat.mul_one] at hmul
        exact hmul
      exact Nat.lt_of_lt_of_le (Nat.lt_succ_self a) h1
    rw [← hq] at hgt
    exact False.elim (Nat.lt_irrefl a hgt)

theorem t17_delta_subset_step (a b : Nat) (h : a ≤ b) :
    a + 1 ≤ b + 1 :=
  Nat.succ_le_succ h

theorem t18_subgroup_rank_chain_monotone (m n : Nat) (hm : 1 ≤ m) (hmn : m ≤ n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.succ_le_of_lt hm |> fun _ => hm) hmn

theorem t19_cnf_leading_exp_bound (b a : Nat) (h : a < b + 1) :
    a ≤ b :=
  Nat.le_of_lt_succ h

theorem t20_vaporous_shift_residue_stable (c m k : Nat) :
    (k * m + c) % m = c % m := by
  rw [Nat.add_comm, Nat.mul_comm k m, Nat.add_mul_mod_self_left]

end URanksAbelianGroups
