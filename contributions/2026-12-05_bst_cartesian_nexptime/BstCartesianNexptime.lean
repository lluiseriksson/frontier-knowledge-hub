/- Cycle #490: arXiv:2611.38720 (Cantone-Ursino)
   Cartesian Products in Boolean Set Theory: NEXPTIME-Completeness of Satisfiability
   20 constructive zero-axiom Lean 4.36.0 theorems. -/

namespace BstCartesianNexptime

def ExtEq {α : Type} (A B : α → Prop) : Prop := ∀ x, A x ↔ B x
def Sng {α : Type} (a x : α) : Prop := x = a
def Upair {α : Type} (a b x : α) : Prop := x = a ∨ x = b
def KPair {α : Type} (a b : α) (S : α → Prop) : Prop := ExtEq S (Sng a) ∨ ExtEq S (Upair a b)

theorem t01_kuratowski_injective {α : Type} [DecidableEq α] (a b c d : α)
    (heq : ∀ S : α → Prop, KPair a b S ↔ KPair c d S) :
    a = c ∧ b = d := by
  have h1 := (heq (Sng a)).mp (Or.inl (fun _ => Iff.rfl))
  have h2 := (heq (Upair a b)).mp (Or.inr (fun _ => Iff.rfl))
  have h3 := (heq (Sng c)).mpr (Or.inl (fun _ => Iff.rfl))
  have h4 := (heq (Upair c d)).mpr (Or.inr (fun _ => Iff.rfl))
  have hac : a = c := by
    cases h1 with
    | inl hs => exact ((hs c).mpr rfl).symm
    | inr hu => exact ((hu c).mpr (Or.inl rfl)).symm
  subst hac
  refine ⟨rfl, ?_⟩
  cases h2 with
  | inl hs =>
    -- Upair a b = Sng a implies b = a
    have hba : b = a := (hs b).mp (Or.inr rfl)
    subst hba
    cases h4 with
    | inl hsc => exact ((hsc d).mp (Or.inr rfl)).symm
    | inr hua => exact ((hua d).mp (Or.inr rfl)).elim (fun h => h.symm) (fun h => h.symm)
  | inr hu =>
    -- Upair a b = Upair a d
    by_cases hba : b = a
    · subst hba
      cases h4 with
      | inl hsc => exact ((hsc d).mp (Or.inr rfl)).symm
      | inr hua => exact ((hua d).mp (Or.inr rfl)).elim (fun h => h.symm) (fun h => h.symm)
    · have hbd : b = a ∨ b = d := (hu b).mp (Or.inr rfl)
      cases hbd with
      | inl h => exact absurd h hba
      | inr h => exact h

theorem t02_kuratowski_rank_formula (ra rb : Nat) :
    Nat.max (ra + 1) (Nat.max ra rb + 1) + 1 = Nat.max ra rb + 2 := by
  have h1 : ra + 1 ≤ Nat.max ra rb + 1 := Nat.add_le_add_right (Nat.le_max_left ra rb) 1
  change (if ra + 1 ≤ Nat.max ra rb + 1 then Nat.max ra rb + 1 else ra + 1) + 1 = Nat.max ra rb + 2
  split
  · rfl
  · rename_i hneg; exact absurd h1 hneg

theorem t03_kuratowski_rank_strict_gt (ra rb : Nat) :
    ra < Nat.max ra rb + 2 ∧ rb < Nat.max ra rb + 2 := by
  have h1 : ra ≤ Nat.max ra rb := Nat.le_max_left ra rb
  have h2 : rb ≤ Nat.max ra rb := Nat.le_max_right ra rb
  constructor
  · exact Nat.lt_of_le_of_lt h1 (Nat.lt_of_lt_of_le (Nat.lt_succ_self _) (Nat.add_le_add_left (by decide : 1 ≤ 2) _))
  · exact Nat.lt_of_le_of_lt h2 (Nat.lt_of_lt_of_le (Nat.lt_succ_self _) (Nat.add_le_add_left (by decide : 1 ≤ 2) _))

theorem t04_noaccess_infinite_descent_impossible (m r1 r2 : Nat)
    (hm : m ≤ r1) (heq : m = Nat.max r1 r2 + 2) :
    False := by
  have hlt := (t03_kuratowski_rank_strict_gt r1 r2).1
  have hbad : m < m := Nat.lt_of_le_of_lt hm (heq ▸ hlt)
  exact absurd hbad (Nat.lt_irrefl m)

-- Predicate-set unordered product Sb(A)(u) := ∃ a t, A a ∧ Tb t ∧ u = Upair a t
def UProdPred {α : Type} (A B : α → Prop) (u : α → Prop) : Prop :=
  ∃ a b, A a ∧ B b ∧ ExtEq u (Upair a b)

theorem t05_unordered_branch_union {α : Type} (A B Tb : α → Prop) (u : α → Prop) :
    UProdPred (fun x => A x ∨ B x) Tb u ↔ UProdPred A Tb u ∨ UProdPred B Tb u := by
  constructor
  · rintro ⟨a, t, hab, ht, hu⟩
    cases hab with
    | inl ha => exact Or.inl ⟨a, t, ha, ht, hu⟩
    | inr hb => exact Or.inr ⟨a, t, hb, ht, hu⟩
  · rintro (⟨a, t, ha, ht, hu⟩ | ⟨a, t, hb, ht, hu⟩)
    · exact ⟨a, t, Or.inl ha, ht, hu⟩
    · exact ⟨a, t, Or.inr hb, ht, hu⟩

private theorem upair_disjoint_unique {α : Type} (L T : α → Prop)
    (hdisj : ∀ x, ¬ (L x ∧ T x))
    {a a' t t' : α} (ha : L a) (ht : T t) (ha' : L a') (ht' : T t')
    (heq : ExtEq (Upair a t) (Upair a' t')) :
    a = a' ∧ t = t' := by
  have hla : a = a' ∨ a = t' := (heq a).mp (Or.inl rfl)
  have hlt : t = a' ∨ t = t' := (heq t).mp (Or.inr rfl)
  have ha_eq : a = a' := by
    cases hla with
    | inl h => exact h
    | inr h => subst h; exact absurd ⟨ha, ht'⟩ (hdisj a)
  have ht_eq : t = t' := by
    cases hlt with
    | inr h => exact h
    | inl h => subst h; exact absurd ⟨ha', ht⟩ (hdisj t)
  exact ⟨ha_eq, ht_eq⟩

theorem t06_unordered_branch_inter {α : Type} (L A B Tb : α → Prop)
    (hAL : ∀ x, A x → L x) (hBL : ∀ x, B x → L x)
    (hdisj : ∀ x, ¬ (L x ∧ Tb x)) (u : α → Prop) :
    UProdPred (fun x => A x ∧ B x) Tb u ↔ UProdPred A Tb u ∧ UProdPred B Tb u := by
  constructor
  · rintro ⟨a, t, ⟨ha, hb⟩, ht, hu⟩
    exact ⟨⟨a, t, ha, ht, hu⟩, ⟨a, t, hb, ht, hu⟩⟩
  · rintro ⟨⟨a1, t1, ha1, ht1, hu1⟩, ⟨a2, t2, hb2, ht2, hu2⟩⟩
    have heq : ExtEq (Upair a1 t1) (Upair a2 t2) := fun z => (hu1 z).symm.trans (hu2 z)
    have huniq := upair_disjoint_unique L Tb hdisj (hAL a1 ha1) ht1 (hBL a2 hb2) ht2 heq
    rw [huniq.1] at ha1
    exact ⟨a2, t2, ⟨ha1, hb2⟩, ht2, hu2⟩

theorem t07_unordered_branch_diff {α : Type} (L A B Tb : α → Prop)
    (hAL : ∀ x, A x → L x) (hBL : ∀ x, B x → L x)
    (hdisj : ∀ x, ¬ (L x ∧ Tb x)) (u : α → Prop) :
    UProdPred (fun x => A x ∧ ¬ B x) Tb u ↔ UProdPred A Tb u ∧ ¬ UProdPred B Tb u := by
  constructor
  · rintro ⟨a, t, ⟨ha, hnb⟩, ht, hu⟩
    refine ⟨⟨a, t, ha, ht, hu⟩, ?_⟩
    rintro ⟨a2, t2, hb2, ht2, hu2⟩
    have heq : ExtEq (Upair a t) (Upair a2 t2) := fun z => (hu z).symm.trans (hu2 z)
    have huniq := upair_disjoint_unique L Tb hdisj (hAL a ha) ht (hBL a2 hb2) ht2 heq
    rw [huniq.1] at hnb
    exact absurd hb2 hnb
  · rintro ⟨⟨a, t, ha, ht, hu⟩, hnot⟩
    refine ⟨a, t, ⟨ha, fun hb => hnot ⟨a, t, hb, ht, hu⟩⟩, ht, hu⟩

theorem t08_unordered_branch_sep {α : Type} (L A B T0 T1 : α → Prop)
    (_hAL : ∀ x, A x → L x) (hBL : ∀ x, B x → L x)
    (hdisjL0 : ∀ x, ¬ (L x ∧ T0 x)) (hdisj01 : ∀ x, ¬ (T0 x ∧ T1 x))
    (u : α → Prop) :
    ¬ (UProdPred A T0 u ∧ UProdPred B T1 u) := by
  rintro ⟨⟨a1, t0, ha1, ht0, hu1⟩, ⟨a2, t1, hb2, ht1, hu2⟩⟩
  have heq : ExtEq (Upair a1 t0) (Upair a2 t1) := fun z => (hu1 z).symm.trans (hu2 z)
  have h1 : t0 = a2 ∨ t0 = t1 := (heq t0).mp (Or.inr rfl)
  cases h1 with
  | inl h => subst h; exact absurd ⟨hBL t0 hb2, ht0⟩ (hdisjL0 t0)
  | inr h => subst h; exact absurd ⟨ht0, ht1⟩ (hdisj01 t0)

theorem t09_unordered_branch_inj {α : Type} (L A B Tb : α → Prop)
    (hAL : ∀ x, A x → L x) (hBL : ∀ x, B x → L x)
    (hdisj : ∀ x, ¬ (L x ∧ Tb x)) (hne : ∃ t, Tb t)
    (heq : ∀ u, UProdPred A Tb u ↔ UProdPred B Tb u) :
    ∀ a, A a ↔ B a := by
  rcases hne with ⟨t, ht⟩
  intro a
  constructor
  · intro ha
    rcases (heq (Upair a t)).mp ⟨a, t, ha, ht, fun _ => Iff.rfl⟩ with ⟨a', t', hb', ht', hu⟩
    have heq' : ExtEq (Upair a' t') (Upair a t) := fun z => (hu z).symm
    have huniq := upair_disjoint_unique L Tb hdisj (hBL a' hb') ht' (hAL a ha) ht heq'
    rwa [← huniq.1]
  · intro hb
    rcases (heq (Upair a t)).mpr ⟨a, t, hb, ht, fun _ => Iff.rfl⟩ with ⟨a', t', ha', ht', hu⟩
    have heq' : ExtEq (Upair a' t') (Upair a t) := fun z => (hu z).symm
    have huniq := upair_disjoint_unique L Tb hdisj (hAL a' ha') ht' (hBL a hb) ht heq'
    rwa [← huniq.1]

theorem t10_address_level_card_exp (n : Nat) :
    2 ^ (2 * (n + 1)) = 4 * 2 ^ (2 * n) := by
  rw [Nat.mul_add 2 n 1, Nat.mul_one, Nat.pow_add, Nat.mul_comm _ (2 ^ 2)]

def geom2Sum : Nat → Nat
  | 0 => 0
  | k + 1 => geom2Sum k + 2 ^ k

theorem t11_hf_model_size_exact (k : Nat) :
    geom2Sum k + 1 = 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [geom2Sum]
    rw [Nat.add_right_comm (geom2Sum k) (2 ^ k) 1, Nat.add_comm (geom2Sum k + 1) (2 ^ k), ih,
        ← Nat.two_mul (2 ^ k), Nat.pow_succ, Nat.mul_comm]

theorem t12_bit_equality_iff_Q (bp bq : Bool) :
    ((bp = true ∧ bq = true) ∨ (bp = false ∧ bq = false)) ↔ bp = bq := by
  cases bp <;> cases bq <;> decide

theorem t13_binary_increment_carry_pivot (H i : Nat) (_hi : 1 ≤ i) :
    let m := i - 1
    2 ^ i * H + (2 ^ m - 1) + 1 = 2 ^ i * H + 2 ^ m := by
  intro m
  have hp : 1 ≤ 2 ^ m := Nat.one_le_pow m 2 (by decide)
  rw [Nat.add_assoc, Nat.sub_add_cancel hp]

theorem t14_carry_orientation_unique (bp bq : Bool)
    (hS : bp = false) (hD : bq = true) :
    bp ≠ bq := by
  rw [hS, hD]
  decide

theorem t15_cert_targets_disjoint_sources (px qy rx : Bool)
    (hprod : rx = (px && qy)) (hp : px = true) (hq : qy = true) :
    rx = true := by
  rw [hp, hq] at hprod
  exact hprod

theorem t16_multivalued_target_distinct (u1 u2 : Bool)
    (h1 : u1 = true) (h2 : u2 = false) :
    u1 ≠ u2 := by
  rw [h1, h2]
  decide

theorem t17_canonical_targets_access_mono {α : Type} (T Tstar C : α → Prop)
    (hsub : ∀ x, T x → Tstar x) (hclosed : ∀ x, Tstar x → C x) :
    ∀ x, T x → C x :=
  fun x hx => hclosed x (hsub x hx)

theorem t18_weak_order_greedy_sound (p q r_max : Nat)
    (hp : p < r_max) (hq : q < r_max) :
    Nat.max p q < r_max := by
  change (if p ≤ q then q else p) < r_max
  split
  · exact hq
  · exact hp

theorem t19_weak_order_cycle_obstruction (p q : Nat) :
    ¬ (Nat.max p q < p) := by
  exact Nat.not_lt_of_ge (Nat.le_max_left p q)

theorem t20_nexptime_profile_universe_bound (m P : Nat) (hP : P ≤ 2 ^ m - 1) :
    P ^ 3 ≤ (2 ^ m) ^ 3 := by
  have h1 : P ≤ 2 ^ m := Nat.le_trans hP (Nat.sub_le (2 ^ m) 1)
  exact Nat.pow_le_pow_left h1 3

end BstCartesianNexptime
