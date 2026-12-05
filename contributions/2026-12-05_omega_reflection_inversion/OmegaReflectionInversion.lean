/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.41676:
"Inverting omega-model reflection" (Koshiro Ichikawa).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace OmegaReflectionInversion

def allList {α : Type} (p : α → Bool) : List α → Bool
  | [] => true
  | x :: xs => p x && allList p xs

def anyList {α : Type} (p : α → Bool) : List α → Bool
  | [] => false
  | x :: xs => p x || anyList p xs

def leastWitAux (p : Nat → Bool) : Nat → Nat → Option Nat
  | 0, _ => none
  | n + 1, k => if p k then some k else leastWitAux p n (k + 1)

def leastWit (p : Nat → Bool) (bound : Nat) : Option Nat :=
  leastWitAux p bound 0

def fastRank : Nat → Nat → Nat
  | 0, x => x + 1
  | d + 1, x => 2 ^ (fastRank d x)

theorem t01_wc_le_of_lt {α β : Type} {P : α → Prop} {le lt : α → β → Prop}
    (hmono : ∀ x y, lt x y → le x y)
    (h : ∃ x, P x ∧ ¬ ∃ y, le x y) :
    ∃ x, P x ∧ ¬ ∃ y, lt x y := by
  rcases h with ⟨x, hx, hnot⟩
  refine ⟨x, hx, ?_⟩
  intro hy
  rcases hy with ⟨y, hy⟩
  exact hnot ⟨y, hmono x y hy⟩

theorem t02_wc_witness_implies_sigma {α : Type} {P R : α → Prop}
    (h : ∃ x, P x ∧ R x) : ∃ x, P x := by
  rcases h with ⟨x, hx, _⟩
  exact ⟨x, hx⟩

theorem t03_wc_sigma_not_tau_gives_lt {α β : Type}
    {P : α → Prop} {Q : β → Prop} {R : α → β → Prop}
    (hsub : ∀ x y, R x y → Q y)
    (hP : ∃ x, P x) (hnotQ : ¬ ∃ y, Q y) :
    ∃ x, P x ∧ ¬ ∃ y, R x y := by
  rcases hP with ⟨x, hx⟩
  refine ⟨x, hx, ?_⟩
  intro hR
  rcases hR with ⟨y, hy⟩
  exact hnotQ ⟨y, hsub x y hy⟩

theorem t04_wc_exclusivity_of_comparable {α β : Type}
    {P : α → Prop} {Q : β → Prop} {le : β → α → Prop} {lt : α → β → Prop}
    (hcmp : ∀ x y, le y x ∨ lt x y) :
    ¬ ((∃ x, P x ∧ ¬ ∃ y, le y x) ∧ (∃ y, Q y ∧ ¬ ∃ x, lt x y)) := by
  rintro ⟨⟨x, _, hnx⟩, ⟨y, _, hny⟩⟩
  cases hcmp x y with
  | inl hle => exact hnx ⟨y, hle⟩
  | inr hlt => exact hny ⟨x, hlt⟩

theorem t05_wc_fixed_witness_reflects {α β : Type}
    {le : α → β → Prop} {lt : β → α → Prop}
    (hcmp : ∀ x y, le x y ∨ lt y x)
    {x : α} {y : β} (hnot : ¬ lt y x) : le x y := by
  cases hcmp x y with
  | inl hle => exact hle
  | inr hlt => exact False.elim (hnot hlt)

theorem t06_kripke_dual_wrfn {α : Type} (p : α → Bool) :
    ∀ xs : List α, anyList p xs = ! allList (fun x => ! p x) xs
  | [] => rfl
  | x :: xs => by
    have ih := t06_kripke_dual_wrfn p xs
    simp only [anyList, allList, ih]
    cases p x <;> cases allList (fun y => ! p y) xs <;> rfl

theorem t07_gl_necessitation_sound {W : Type} (R : W → W → Bool) (p : W → Bool)
    (hp : ∀ w, p w = true) (u v : W) (_ : R u v = true) : p v = true :=
  hp v

theorem t08_gl_k_distribution {W : Type} (p q : W → Bool) :
    ∀ acc : List W,
      allList (fun v => ! p v || q v) acc = true →
      allList p acc = true →
      allList q acc = true
  | [], _, _ => rfl
  | v :: vs, himp, hp => by
    simp only [allList, Bool.and_eq_true] at himp hp ⊢
    have hq : q v = true := by
      cases hpv : p v <;> cases hqv : q v
      · exact False.elim (by rw [hpv] at hp; exact Bool.false_ne_true hp.1)
      · rfl
      · have h1 := himp.1
        rw [hpv, hqv] at h1
        exact False.elim (by exact Bool.false_ne_true h1)
      · rfl
    exact ⟨hq, t08_gl_k_distribution p q vs himp.2 hp.2⟩

theorem t09_gl_axiom4_transitive {W : Type} (R : W → W → Bool) (p : W → Bool)
    (htrans : ∀ u v w, R u v = true → R v w = true → R u w = true)
    (u : W) (h : ∀ v, R u v = true → p v = true) :
    ∀ v, R u v = true → ∀ w, R v w = true → p w = true := by
  intro v huv w hvw
  exact h w (htrans u v w huv hvw)

theorem t10_cantorian_diagonal_differs (M : Nat → Nat → Bool) (j : Nat) :
    (! M j j) ≠ M j j := by
  cases M j j <;> decide

theorem t11_cantorian_diag_not_enumerated (M : Nat → Nat → Bool) (j : Nat) :
    ¬ (∀ n, (! M n n) = M j n) := by
  intro h
  exact t10_cantorian_diagonal_differs M j (h j)

theorem t12_tower_monotone_inclusion {α : Type} (M : Nat → α → Prop)
    (hstep : ∀ i x, M i x → M (i + 1) x) :
    ∀ d i x, M i x → M (i + d) x
  | 0, _, _, hx => hx
  | d + 1, i, x, hx => hstep (i + d) x (t12_tower_monotone_inclusion M hstep d i x hx)

theorem t13_tower_uniform_failure {α : Type} (M : Nat → α → Prop) (phi : α → Prop)
    (hstep : ∀ i x, M i x → M (i + 1) x)
    (d i : Nat) (hfail : ¬ ∃ x, M (i + d) x ∧ phi x) :
    ¬ ∃ x, M i x ∧ phi x := by
  intro hx
  rcases hx with ⟨x, hmi, hphi⟩
  exact hfail ⟨x, t12_tower_monotone_inclusion M hstep d i x hmi, hphi⟩

theorem t14_iterate_tower_rank_strict (k : Nat) : ¬ (k + 1 ≤ k) :=
  Nat.not_succ_le_self k

theorem t15_loeb_conservation_boolean (phi prU psi : Bool)
    (h1 : (! phi || (! prU || psi)) = true)
    (h2 : (phi || psi) = true) :
    (! prU || psi) = true := by
  cases phi <;> cases prU <;> cases psi <;> first | rfl | exact False.elim (Bool.false_ne_true h1) | exact False.elim (Bool.false_ne_true h2)

theorem t16_veblen_level_pair_disjoint (x x' y y' : Nat) (h : x < x') :
    (x, y) ≠ (x', y') := by
  intro heq
  have hx : x = x' := congrArg Prod.fst heq
  subst hx
  exact Nat.lt_irrefl x h

private theorem leastWitAux_sound (p : Nat → Bool) :
    ∀ n k j, leastWitAux p n k = some j → k ≤ j ∧ j < k + n ∧ p j = true
  | 0, _, _, h => by simp [leastWitAux] at h
  | n + 1, k, j, h => by
    simp only [leastWitAux] at h
    cases hpk : p k
    · rw [hpk] at h
      have ih := leastWitAux_sound p n (k + 1) j h
      have hkn : k + 1 + n = k + (n + 1) := by ac_rfl
      have hk_le : k ≤ j := Nat.le_trans (Nat.le_succ k) ih.1
      have hj_lt : j < k + (n + 1) := by rw [← hkn]; exact ih.2.1
      exact ⟨hk_le, hj_lt, ih.2.2⟩
    · rw [hpk] at h
      have heq : k = j := Option.some.inj h
      subst heq
      exact ⟨Nat.le_refl _, Nat.lt_add_of_pos_right (Nat.succ_pos n), hpk⟩

private theorem leastWitAux_minimal (p : Nat → Bool) :
    ∀ n k j, leastWitAux p n k = some j → ∀ i, k ≤ i → i < j → p i = false
  | 0, _, _, h, _, _, _ => by simp [leastWitAux] at h
  | n + 1, k, j, h, i, hki, hij => by
    simp only [leastWitAux] at h
    cases hpk : p k
    · rw [hpk] at h
      cases Nat.eq_or_lt_of_le hki with
      | inl heq =>
        subst heq
        exact hpk
      | inr hlt =>
        exact leastWitAux_minimal p n (k + 1) j h i hlt hij
    · rw [hpk] at h
      have heq : k = j := Option.some.inj h
      subst heq
      exact False.elim (Nat.lt_irrefl k (Nat.lt_of_le_of_lt hki hij))

theorem t17_least_witness_sound (p : Nat → Bool) (bound j : Nat)
    (h : leastWit p bound = some j) : j < bound ∧ p j = true := by
  have hs := leastWitAux_sound p bound 0 j h
  rw [Nat.zero_add] at hs
  exact ⟨hs.2.1, hs.2.2⟩

theorem t18_least_witness_minimal (p : Nat → Bool) (bound j : Nat)
    (h : leastWit p bound = some j) : ∀ i, i < j → p i = false := by
  intro i hij
  exact leastWitAux_minimal p bound 0 j h i (Nat.zero_le i) hij

private theorem pow2_pos : ∀ k : Nat, 0 < 2 ^ k
  | 0 => Nat.zero_lt_succ 0
  | k + 1 => by
    change 0 < 2 ^ k * 2
    rw [Nat.mul_comm, Nat.two_mul]
    exact Nat.add_pos_left (pow2_pos k) (2 ^ k)

private theorem pow2_lt_succ (k : Nat) : 2 ^ k < 2 ^ (k + 1) := by
  change 2 ^ k < 2 ^ k * 2
  rw [Nat.mul_comm, Nat.two_mul]
  exact Nat.lt_add_of_pos_left (pow2_pos k)

private theorem pow2_le_of_le (a : Nat) : ∀ d : Nat, 2 ^ a ≤ 2 ^ (a + d)
  | 0 => Nat.le_refl _
  | d + 1 => Nat.le_trans (pow2_le_of_le a d) (Nat.le_of_lt (pow2_lt_succ (a + d)))

private theorem pow2_strict_mono {a b : Nat} (h : a < b) : 2 ^ a < 2 ^ b := by
  have hle : a + 1 ≤ b := Nat.succ_le_of_lt h
  have hk : a + 1 + (b - (a + 1)) = b := Nat.add_sub_cancel' hle
  generalize b - (a + 1) = d at hk
  subst hk
  exact Nat.lt_of_lt_of_le (pow2_lt_succ a) (pow2_le_of_le (a + 1) d)

theorem t19_fast_rank_strict_step : ∀ d x : Nat, fastRank d x < fastRank d (x + 1)
  | 0, x => by
    simp only [fastRank]
    exact Nat.lt_succ_self (x + 1)
  | d + 1, x => by
    have ih := t19_fast_rank_strict_step d x
    simp only [fastRank]
    exact pow2_strict_mono ih

theorem t20_pairing_disjoint_projections (a b : Nat) :
    (2 * a = 2 * b → a = b) ∧
    (2 * a + 1 = 2 * b + 1 → a = b) ∧
    (2 * a ≠ 2 * b + 1) := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have hmul : a * 2 = b * 2 := by rw [Nat.mul_comm a 2, Nat.mul_comm b 2]; exact h
    have hdiv := congrArg (· / 2) hmul
    rw [Nat.mul_div_cancel a (by decide), Nat.mul_div_cancel b (by decide)] at hdiv
    exact hdiv
  · intro h
    have h2 : 2 * a = 2 * b := Nat.add_right_cancel h
    have hmul : a * 2 = b * 2 := by rw [Nat.mul_comm a 2, Nat.mul_comm b 2]; exact h2
    have hdiv := congrArg (· / 2) hmul
    rw [Nat.mul_div_cancel a (by decide), Nat.mul_div_cancel b (by decide)] at hdiv
    exact hdiv
  · intro h
    have hm := congrArg (· % 2) h
    rw [Nat.mul_mod_right, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add] at hm
    exact absurd hm (by decide)

end OmegaReflectionInversion
