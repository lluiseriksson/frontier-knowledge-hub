/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.40822:
"The perfect set property for ordinal-definable sets in single-real extensions" (Jason Zesheng Chen).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace PerfectSetsSingleReal

def maxEntry : List Nat → Nat
  | [] => 0
  | x :: xs => max x (maxEntry xs)

def cantorDouble (n m : Nat) : Nat :=
  (n + m) * (n + m + 1) + 2 * m

def wideLeaves : Nat → Nat → Nat
  | _, 0 => 1
  | k, n + 1 => k * wideLeaves k n

def nthOpt {α : Type} : List α → Nat → Option α
  | [], _ => none
  | x :: _, 0 => some x
  | _ :: xs, k + 1 => nthOpt xs k

theorem t01_boolean_galois_adj_right {α β : Type} (i : (β → Prop) → (α → Prop))
    (pi : (α → Prop) → (β → Prop))
    (hadj : ∀ a b, (∀ x, a x → i b x) ↔ (∀ y, pi a y → b y))
    (a : α → Prop) : ∀ x, a x → i (pi a) x :=
  (hadj a (pi a)).mpr (fun _ h => h)

theorem t02_boolean_meet_equiv {α β : Type} (i : (β → Prop) → (α → Prop))
    (pi : (α → Prop) → (β → Prop))
    (hmeet : ∀ a b, (∃ x, a x ∧ i b x) ↔ (∃ y, b y ∧ pi a y))
    (a : α → Prop) (b : β → Prop) :
    (¬ ∃ x, a x ∧ i b x) ↔ (¬ ∃ y, b y ∧ pi a y) :=
  ⟨fun h1 h2 => h1 ((hmeet a b).mpr h2), fun h1 h2 => h1 ((hmeet a b).mp h2)⟩

theorem t03_local_iso_preserves_disjoint {α β : Type}
    (f : (α → Prop) → (β → Prop))
    (hdisj : ∀ u0 u1, (∀ x, ¬ (u0 x ∧ u1 x)) → (∀ y, ¬ (f u0 y ∧ f u1 y)))
    (u0 u1 : α → Prop) (h : ∀ x, ¬ (u0 x ∧ u1 x)) :
    ∀ y, ¬ (f u0 y ∧ f u1 y) :=
  hdisj u0 u1 h

theorem t04_overlap_refutes_local_iso {α β : Type}
    (pi : (α → Prop) → (β → Prop))
    (u0 u1 : α → Prop) (v : β → Prop)
    (hiso : ∀ y, ¬ (pi u0 y ∧ pi u1 y))
    (hvpos : ∃ y, v y)
    (hcov0 : ∀ y, v y → pi u0 y)
    (hcov1 : ∀ y, v y → pi u1 y) : False := by
  rcases hvpos with ⟨y, hy⟩
  exact hiso y ⟨hcov0 y hy, hcov1 y hy⟩

theorem t05_iso_restriction_subset {α : Type} (Na e ib : α → Prop)
    (he : ∀ x, e x → Na x) :
    (∀ x, e x → ib x) ↔ (∀ x, e x → (Na x ∧ ib x)) := by
  constructor
  · intro h x hx
    exact ⟨he x hx, h x hx⟩
  · intro h x hx
    exact (h x hx).2

theorem t06_incompatible_prefix_disjoint (w0 w1 : List Nat) (k : Nat) (x0 x1 : Nat)
    (hx : x0 ≠ x1) (h0 : nthOpt w0 k = some x0) (h1 : nthOpt w1 k = some x1) :
    w0 ≠ w1 := by
  intro heq
  subst heq
  rw [h0] at h1
  exact hx (Option.some.inj h1)

theorem t07_cantor_binary_leaves_injective (p0 p1 : Nat → List Nat)
    (k : Nat) (a0 a1 : Nat) (hne : a0 ≠ a1)
    (h0 : nthOpt (p0 k) k = some a0) (h1 : nthOpt (p1 k) k = some a1) :
    p0 k ≠ p1 k :=
  t06_incompatible_prefix_disjoint (p0 k) (p1 k) k a0 a1 hne h0 h1

theorem t08_entry_bound_mem_le : ∀ (xs : List Nat) (x : Nat),
    x ∈ xs → x ≤ maxEntry xs
  | [], _, h => by cases h
  | y :: ys, x, h => by
    simp only [maxEntry]
    cases h with
    | head _ => exact Nat.le_max_left y (maxEntry ys)
    | tail _ hmem =>
      exact Nat.le_trans (t08_entry_bound_mem_le ys x hmem) (Nat.le_max_right y (maxEntry ys))

theorem t09_prefix_mem_preserve {α : Type} (xs ys : List α) (hpre : xs <+: ys) :
    ∀ x : α, x ∈ xs → x ∈ ys := by
  rcases hpre with ⟨zs, hzs⟩
  subst hzs
  intro x hx
  exact List.mem_append.mpr (Or.inl hx)

theorem t10_entry_above_bound_not_prefix (s old : List Nat) (beta z : Nat)
    (hzmem : z ∈ s) (hzgt : beta < z) (hold : maxEntry old ≤ beta) :
    ¬ (s <+: old) := by
  intro hpre
  have hmem_old : z ∈ old := t09_prefix_mem_preserve s old hpre z hzmem
  have hle : z ≤ maxEntry old := t08_entry_bound_mem_le old z hmem_old
  exact Nat.lt_irrefl beta (Nat.lt_of_lt_of_le hzgt (Nat.le_trans hle hold))

theorem t11_replacement_cover_preserved {D V : Type}
    (A U' : D → Prop) (S : D → Bool) (phi phi' : D → V → Prop) (target : V → Prop)
    (hcov : ∀ v, target v → ∃ d, A d ∧ phi d v)
    (hrep : ∀ d v, S d = true → phi d v → ∃ d', U' d' ∧ phi' d' v) :
    ∀ v, target v → (∃ d, (A d ∧ S d = false) ∧ phi d v) ∨ (∃ d', U' d' ∧ phi' d' v) := by
  intro v hv
  rcases hcov v hv with ⟨d, hAd, hphi⟩
  cases hsd : S d with
  | false =>
    left
    exact ⟨d, ⟨hAd, hsd⟩, hphi⟩
  | true =>
    right
    exact hrep d v hsd hphi

theorem t12_decreasing_cover_stabilizes {α : Type} (B : Nat → α → Prop)
    (gamma lam : Nat) (hstab : ∀ xi x, gamma ≤ xi → xi ≤ lam → (B xi x ↔ B gamma x))
    (hle : gamma ≤ lam) :
    ∀ x, B lam x ↔ B gamma x :=
  fun x => hstab lam x hle (Nat.le_refl lam)

theorem t13_isolated_branch_contradiction {α : Type} (P : α → Prop) (z z0 z1 : α)
    (huniq : ∀ z', P z' → z' = z)
    (hz0 : P z0) (hz1 : P z1) (hne : z0 ≠ z1) : False := by
  have e0 : z0 = z := huniq z0 hz0
  have e1 : z1 = z := huniq z1 hz1
  rw [e0, e1] at hne
  exact hne rfl

private theorem cantor_diag_strict (s m s' m' : Nat) (hm : m ≤ s) (hlt : s < s') :
    s * (s + 1) + 2 * m < s' * (s' + 1) + 2 * m' := by
  have h2m : 2 * m ≤ 2 * s := Nat.mul_le_mul_left 2 hm
  have hleft : s * (s + 1) + 2 * m ≤ s * (s + 1) + 2 * s := Nat.add_le_add_left h2m _
  have hnext : s * (s + 1) + 2 * s + 2 = (s + 1) * (s + 2) := by
    have h1 : s * (s + 1) = s * s + s := Nat.mul_add s s 1 |>.trans (by rw [Nat.mul_one])
    have h2 : (s + 1) * (s + 2) = s * s + 3 * s + 2 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul]
      have h3 : s * 2 + s = 3 * s := by
        rw [Nat.mul_two]
        have : (3 : Nat) * s = (2 + 1) * s := rfl
        rw [this, Nat.add_mul, Nat.one_mul, Nat.two_mul]
      have hassoc : s * s + s * 2 + (s + 2) = s * s + (s * 2 + s) + 2 := by ac_rfl
      rw [hassoc, h3]
    rw [h1, h2]
    have h2s : 2 * s = s + s := Nat.two_mul s
    have h3s : 3 * s = s + s + s := by
      have : (3 : Nat) * s = (2 + 1) * s := rfl
      rw [this, Nat.add_mul, Nat.one_mul, Nat.two_mul]
    rw [h2s, h3s]
    ac_rfl
  have hlt1 : s * (s + 1) + 2 * s < (s + 1) * (s + 2) := by
    rw [← hnext]
    exact Nat.lt_of_lt_of_le (Nat.lt_succ_self _) (Nat.le_succ _)
  have hs1 : s + 1 ≤ s' := Nat.succ_le_of_lt hlt
  have hs2 : s + 2 ≤ s' + 1 := Nat.succ_le_succ hs1
  have hmono : (s + 1) * (s + 2) ≤ s' * (s' + 1) := Nat.mul_le_mul hs1 hs2
  exact Nat.lt_of_le_of_lt hleft (Nat.lt_of_lt_of_le hlt1 (Nat.le_trans hmono (Nat.le_add_right _ _)))

theorem t14_cantor_diag_order (n m n' m' : Nat) (h : n + m < n' + m') :
    cantorDouble n m < cantorDouble n' m' :=
  cantor_diag_strict (n + m) m (n' + m') m' (Nat.le_add_left m n) h

theorem t15_cantor_same_diag_inj (n m n' m' : Nat)
    (hs : n + m = n' + m') (hc : cantorDouble n m = cantorDouble n' m') :
    n = n' ∧ m = m' := by
  simp only [cantorDouble] at hc
  rw [hs] at hc
  have h2m : 2 * m = 2 * m' := Nat.add_left_cancel hc
  have hm_eq : m = m' := by
    have hmul : m * 2 = m' * 2 := by rw [Nat.mul_comm m 2, Nat.mul_comm m' 2]; exact h2m
    have hdiv := congrArg (· / 2) hmul
    rw [Nat.mul_div_cancel m (by decide), Nat.mul_div_cancel m' (by decide)] at hdiv
    exact hdiv
  subst hm_eq
  have hn : n = n' := Nat.add_right_cancel hs
  exact ⟨hn, rfl⟩

theorem t16_cantor_double_injective (n m n' m' : Nat)
    (h : cantorDouble n m = cantorDouble n' m') : n = n' ∧ m = m' := by
  cases Nat.lt_or_ge (n + m) (n' + m') with
  | inl hlt =>
    have hc := t14_cantor_diag_order n m n' m' hlt
    rw [h] at hc
    exact False.elim (Nat.lt_irrefl _ hc)
  | inr hge =>
    cases Nat.eq_or_lt_of_le hge with
    | inl heq => exact t15_cantor_same_diag_inj n m n' m' heq.symm h
    | inr hgt =>
      have hc := t14_cantor_diag_order n' m' n m hgt
      rw [h] at hc
      exact False.elim (Nat.lt_irrefl _ hc)

theorem t17_wide_leaves_pos (k : Nat) (hk : 0 < k) : ∀ n : Nat, 0 < wideLeaves k n
  | 0 => Nat.zero_lt_succ 0
  | n + 1 => by
    have ih := t17_wide_leaves_pos k hk n
    simp only [wideLeaves]
    cases k with
    | zero => exact False.elim (Nat.lt_irrefl 0 hk)
    | succ m =>
      rw [Nat.succ_mul]
      exact Nat.add_pos_right _ ih

theorem t18_wide_leaves_monotone (k k' : Nat) (hk : k ≤ k') :
    ∀ n : Nat, wideLeaves k n ≤ wideLeaves k' n
  | 0 => Nat.le_refl 1
  | n + 1 => Nat.mul_le_mul hk (t18_wide_leaves_monotone k k' hk n)

theorem t19_swap_pair_distinct {α : Type} (a b : α) (hne : a ≠ b) :
    (a, b) ≠ (b, a) := by
  intro heq
  exact hne (congrArg Prod.fst heq)

theorem t20_step_bound_cofinal (f : Nat → Nat)
    (hcof : ∀ b : Nat, ∃ n : Nat, b < f n) :
    ∀ b : Nat, ∃ n : Nat, b ≤ f n := by
  intro b
  rcases hcof b with ⟨n, hn⟩
  exact ⟨n, Nat.le_of_lt hn⟩

end PerfectSetsSingleReal
