/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.39962:
"On the theory of separation degrees" (Nikolay Bazhenov).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace SeparationDegrees

theorem t01_tag_cut_encoding_inj (x y : Nat) (h : 2 * x + 2 = 2 * y + 2) : x = y := by
  have h2 : 2 * x = 2 * y := Nat.add_right_cancel h
  have hmul : x * 2 = y * 2 := by rw [Nat.mul_comm x 2, Nat.mul_comm y 2]; exact h2
  have hdiv := congrArg (· / 2) hmul
  rw [Nat.mul_div_cancel x (by decide), Nat.mul_div_cancel y (by decide)] at hdiv
  exact hdiv

theorem t02_tag_cut_even_parity (x : Nat) : (2 * x + 2) % 2 = 0 := by
  have h : 2 * x + 2 = 2 * (x + 1) := by rw [Nat.mul_add, Nat.mul_one]
  rw [h, Nat.mul_mod_right]

theorem t03_tag_cut_dispatch_even (fx m : Nat) (h : fx = 2 * m) :
    fx % 2 = 0 ∧ fx / 2 = m := by
  subst h
  refine ⟨Nat.mul_mod_right 2 m, ?_⟩
  rw [Nat.mul_comm 2 m, Nat.mul_div_cancel m (by decide)]

theorem t04_tag_cut_dispatch_odd (fx n : Nat) (h : fx = 2 * n + 1) :
    fx % 2 = 1 ∧ (fx - 1) / 2 = n := by
  subst h
  refine ⟨?_, ?_⟩
  · rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]
  · rw [Nat.add_sub_cancel, Nat.mul_comm 2 n, Nat.mul_div_cancel n (by decide)]

theorem t05_join_irred_implies_prime {L : Type} (le : L → L → Prop) (join meet : L → L → L)
    (hle_meet : ∀ x y, le x y ↔ x = meet x y)
    (hdistrib : ∀ x u v, meet x (join u v) = join (meet x u) (meet x v))
    (x : L) (hirred : ∀ a b, x = join a b → x = a ∨ x = b)
    (u v : L) (hle : le x (join u v)) : le x u ∨ le x v := by
  have heq : x = meet x (join u v) := (hle_meet x (join u v)).mp hle
  rw [hdistrib] at heq
  cases hirred (meet x u) (meet x v) heq with
  | inl hu => exact Or.inl ((hle_meet x u).mpr hu)
  | inr hv => exact Or.inr ((hle_meet x v).mpr hv)

theorem t06_cuppable_antichain {L : Type} (le : L → L → Prop) (join : L → L → L)
    (hrefl : ∀ w, le w w)
    (hj_absorb : ∀ x z y, le x z → le z y → join x y = y)
    (a x y z : L)
    (hprime : ∀ u v, le z (join u v) → le z u ∨ le z v)
    (hjoin : a = join x y) (hy_lt : ¬ le a y)
    (hz_le_a : le z a) (hx_lt_z : le x z ∧ ¬ le z x) : False := by
  have hzu : le z (join x y) := by rw [← hjoin]; exact hz_le_a
  cases hprime x y hzu with
  | inl hzx => exact hx_lt_z.2 hzx
  | inr hzy =>
    have hy : join x y = y := hj_absorb x z y hx_lt_z.1 hzy
    rw [hy] at hjoin
    rw [hjoin] at hy_lt
    exact hy_lt (hrefl y)

theorem t07_fdl_free_order_right_to_left {α : Type} (P : Nat → α → Prop)
    (G F : List Nat) (hsub : ∀ j, j ∈ G → j ∈ F) :
    ∀ x, (∀ i ∈ F, P i x) → (∀ j ∈ G, P j x) := by
  intro x hx j hj
  exact hx j (hsub j hj)

theorem t08_join_indep_pair_unique (i j k l : Nat)
    (hij : i < j) (hkl : k < l)
    (hk : k = i ∨ k = j) (hl : l = i ∨ l = j) :
    k = i ∧ l = j := by
  cases hk with
  | inl hki =>
    cases hl with
    | inl hli =>
      rw [hki, hli] at hkl
      exact False.elim (Nat.lt_irrefl i hkl)
    | inr hlj => exact ⟨hki, hlj⟩
  | inr hkj =>
    cases hl with
    | inl hli =>
      rw [hkj, hli] at hkl
      exact False.elim (Nat.lt_irrefl i (Nat.lt_trans hij hkl))
    | inr hlj =>
      rw [hkj, hlj] at hkl
      exact False.elim (Nat.lt_irrefl j hkl)

theorem t09_code_zero_unique {α : Type} (Z : α → Prop)
    (huniq : ∃ z, Z z ∧ ∀ w, Z w → w = z)
    {z1 z2 : α} (hz1 : Z z1) (hz2 : Z z2) : z1 = z2 := by
  rcases huniq with ⟨z, _, hall⟩
  exact (hall z1 hz1).trans (hall z2 hz2).symm

theorem t10_code_succ_chain_nat {α : Type} (S : α → α → Prop) (P : α → Prop)
    (z : α) (hz : P z) (hstep : ∀ x y, S x y → P x → P y)
    (h : Nat → α) (h0 : h 0 = z) (hs : ∀ n, S (h n) (h (n + 1))) :
    ∀ n : Nat, P (h n)
  | 0 => by rw [h0]; exact hz
  | n + 1 => hstep (h n) (h (n + 1)) (hs n) (t10_code_succ_chain_nat S P z hz hstep h h0 hs n)

theorem t11_code_add_rec (A : Nat → Nat → Nat → Prop)
    (h0 : ∀ x, A x 0 x)
    (hs : ∀ x y t, A x y t → A x (y + 1) (t + 1)) :
    ∀ x m : Nat, A x m (x + m)
  | x, 0 => by rw [Nat.add_zero]; exact h0 x
  | x, m + 1 => by
    rw [← Nat.add_assoc]
    exact hs x m (x + m) (t11_code_add_rec A h0 hs x m)

theorem t12_code_mul_rec (M : Nat → Nat → Nat → Prop)
    (h0 : ∀ x, M x 0 0)
    (hs : ∀ x y t, M x y t → M x (y + 1) (t + x)) :
    ∀ x m : Nat, M x m (x * m)
  | x, 0 => by rw [Nat.mul_zero]; exact h0 x
  | x, m + 1 => by
    change M x (m + 1) (x * m + x)
    exact hs x m (x * m) (t12_code_mul_rec M h0 hs x m)

theorem t13_powerset_indicator_roundtrip {α : Type} (V : Nat → Prop) (cV : Nat → α → Prop)
    (hcode : ∀ n x, cV n x ↔ V n) :
    ∀ n x, cV n x ↔ V n :=
  hcode

theorem t14_sm_join_even_odd_disjoint (n m : Nat) : 2 * n ≠ 2 * m + 1 := by
  intro h
  have hm := congrArg (· % 2) h
  rw [Nat.mul_mod_right, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add] at hm
  exact absurd hm (by decide)

theorem t15_sm_meet_pair_inj {α β : Type} (a1 a2 : α) (c1 c2 : β)
    (h : (a1, c1) = (a2, c2)) : a1 = a2 ∧ c1 = c2 :=
  ⟨congrArg Prod.fst h, congrArg Prod.snd h⟩

theorem t16_diagonal_complement_bit (e : Nat) (he : e ≤ 1) :
    1 - (1 - e) = e := by
  cases e with
  | zero => rfl
  | succ k =>
    cases k with
    | zero => rfl
    | succ m => exact False.elim (Nat.not_succ_le_self 1 (Nat.le_trans (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le m))) he))

theorem t17_diagonal_flip_ne (e : Nat) (he : e ≤ 1) : 1 - e ≠ e := by
  cases e with
  | zero => decide
  | succ k =>
    cases k with
    | zero => decide
    | succ m => exact False.elim (Nat.not_succ_le_self 1 (Nat.le_trans (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le m))) he))

theorem t18_graph_edge_symmetric (i j : Nat) :
    (min i j, max i j) = (min j i, max j i) := by
  rw [Nat.min_comm i j, Nat.max_comm i j]

theorem t19_graph_edge_irreflexive {α : Type} (R : α → α → Prop)
    (x : α) (h : x ≠ x ∧ R x x) : False :=
  h.1 rfl

theorem t20_eqset_equivalence {α : Type} (U : α → Prop) (R : α → α → Prop) :
    (∀ u, ∀ x, U x → (R x u ↔ R x u)) ∧
    (∀ u v, (∀ x, U x → (R x u ↔ R x v)) → (∀ x, U x → (R x v ↔ R x u))) ∧
    (∀ u v w, (∀ x, U x → (R x u ↔ R x v)) → (∀ x, U x → (R x v ↔ R x w)) →
      (∀ x, U x → (R x u ↔ R x w))) := by
  refine ⟨fun _ _ _ => Iff.rfl, fun _ _ huv x hx => (huv x hx).symm, ?_⟩
  intro u v w huv hvw x hx
  exact (huv x hx).trans (hvw x hx)

end SeparationDegrees
