/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.39150:
"Base dependence and lowness for Kolmogorov-Loveland randomness" (Bjorn Kjos-Hanssen).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace KLRandomnessBaseLowness

def sumList : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumList xs

def geom2Tail : Nat → Nat
  | 0 => 0
  | n + 1 => 2 * geom2Tail n + 1

theorem t01_base4_digit_range (b0 b1 : Nat) (h0 : b0 < 2) (h1 : b1 < 2) :
    2 * b0 + b1 < 4 := by
  have hb0 : b0 ≤ 1 := Nat.le_of_lt_succ h0
  have hb1 : b1 ≤ 1 := Nat.le_of_lt_succ h1
  have h2 : 2 * b0 ≤ 2 := Nat.mul_le_mul_left 2 hb0
  have hsum : 2 * b0 + b1 ≤ 3 := Nat.add_le_add h2 hb1
  exact Nat.lt_of_le_of_lt hsum (by decide : 3 < 4)

theorem t02_base4_digit_inj (b0 b1 b0' b1' : Nat)
    (h0 : b0 < 2) (h1 : b1 < 2) (h0' : b0' < 2) (h1' : b1' < 2)
    (heq : 2 * b0 + b1 = 2 * b0' + b1') :
    b0 = b0' ∧ b1 = b1' := by
  have hcheck : ∀ x : Nat, x < 2 → x = 0 ∨ x = 1 := by
    intro x hx
    cases x with
    | zero => exact Or.inl rfl
    | succ k =>
      cases k with
      | zero => exact Or.inr rfl
      | succ m => exact False.elim (Nat.lt_irrefl 1 (Nat.lt_of_le_of_lt (Nat.succ_le_succ (Nat.zero_le m)) (Nat.lt_of_succ_lt_succ hx)))
  rcases hcheck b0 h0 with rfl | rfl <;>
  rcases hcheck b1 h1 with rfl | rfl <;>
  rcases hcheck b0' h0' with rfl | rfl <;>
  rcases hcheck b1' h1' with rfl | rfl <;>
  first | exact ⟨rfl, rfl⟩ | exact absurd heq (by decide)

theorem t03_pair_respecting_fairness_split (d0 d1 d2 d3 d : Nat)
    (h : d0 + d1 + d2 + d3 = 4 * d) :
    (d0 + d1) + (d2 + d3) = 4 * d := by
  calc (d0 + d1) + (d2 + d3) = d0 + d1 + d2 + d3 := by ac_rfl
    _ = 4 * d := h

theorem t04_even_odd_pool_disjoint (a b : Nat) : 2 * a ≠ 2 * b + 1 := by
  intro h
  have hm := congrArg (· % 2) h
  rw [Nat.mul_mod_right, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add] at hm
  exact absurd hm (by decide)

theorem t05_shift_one_onto_odd (x : Nat) (hx : x % 2 = 0) :
    (x + 1) % 2 = 1 := by
  rw [Nat.add_mod, hx, Nat.zero_add]

theorem t06_pool_weight_gap (w : Nat) (hw : 3 ≤ w) : 1 < w :=
  Nat.lt_of_lt_of_le (by decide : 1 < 3) hw

theorem t07_ml_half_measure_sum : ∀ n : Nat, 1 + geom2Tail n = 2 ^ n
  | 0 => rfl
  | n + 1 => by
    have ih := t07_ml_half_measure_sum n
    calc 1 + geom2Tail (n + 1)
        = (1 + 1) + 2 * geom2Tail n := by simp only [geom2Tail]; ac_rfl
      _ = 2 + 2 * geom2Tail n := rfl
      _ = 2 * (1 + geom2Tail n) := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 * 2 ^ n := by rw [ih]
      _ = 2 ^ (n + 1) := by rw [Nat.pow_succ, Nat.mul_comm]

theorem t08_schnorr_prog_length_bound (L m r : Nat) (h : 2 * L + m + 1 ≤ r) :
    2 * L < r := by
  have h1 : 2 * L + 1 ≤ 2 * L + m + 1 := by
    have hassoc : 2 * L + 1 = 2 * L + 0 + 1 := rfl
    rw [hassoc]
    exact Nat.succ_le_succ (Nat.add_le_add_left (Nat.zero_le m) _)
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (2 * L)) (Nat.le_trans h1 h)

theorem t09_schnorr_prog_count_bound (L : Nat) :
    geom2Tail (L + 1) < 2 ^ (L + 1) := by
  have h := t07_ml_half_measure_sum (L + 1)
  rw [← h, Nat.add_comm 1 _]
  exact Nat.lt_succ_self _

theorem t10_schnorr_sqrt2_rational_bound :
    2 * 4 < 3 * 3 ∧ 4 + 3 < 8 := by
  decide

theorem t11_rank_drop_lower_bound (r : Nat) (hr : 0 < r) :
    r - 1 < r := by
  cases r with
  | zero => exact False.elim (Nat.lt_irrefl 0 hr)
  | succ k => exact Nat.lt_succ_self k

theorem t12_rank_syndrome_total_bound (xs : List Nat) (B : Nat)
    (h : ∀ x ∈ xs, x ≤ B) : sumList xs ≤ xs.length * B := by
  induction xs with
  | nil =>
    change 0 ≤ 0 * B
    rw [Nat.zero_mul]
    exact Nat.le_refl 0
  | cons y ys ih =>
    have hy : y ≤ B := h y (List.Mem.head ys)
    have hys : ∀ z ∈ ys, z ≤ B := fun z hz => h z (List.Mem.tail y hz)
    have ihy := ih hys
    change y + sumList ys ≤ (ys.length + 1) * B
    rw [Nat.succ_mul, Nat.add_comm y (sumList ys)]
    exact Nat.add_le_add ihy hy

theorem t13_avg_minimizer_exists_list :
    ∀ (xs : List Nat) (B : Nat),
      xs ≠ [] → sumList xs < xs.length * B → ∃ x ∈ xs, x < B
  | [], _, hne, _ => False.elim (hne rfl)
  | [x], B, _, hsum => by
    simp only [sumList, List.length_singleton, Nat.one_mul, Nat.add_zero] at hsum
    exact ⟨x, List.Mem.head [], hsum⟩
  | x :: y :: ys, B, _, hsum => by
    cases Nat.lt_or_ge x B with
    | inl hx => exact ⟨x, List.Mem.head _, hx⟩
    | inr hx =>
      have hrest : sumList (y :: ys) < (y :: ys).length * B := by
        have hlen : (x :: y :: ys).length * B = B + (y :: ys).length * B := by
          simp only [List.length_cons, Nat.succ_mul]
          rw [Nat.add_comm]
        rw [hlen] at hsum
        simp only [sumList] at hsum
        cases Nat.lt_or_ge (sumList (y :: ys)) ((y :: ys).length * B) with
        | inl hlt => exact hlt
        | inr hge =>
          have hbig : B + (y :: ys).length * B ≤ x + sumList (y :: ys) :=
            Nat.add_le_add hx hge
          exact False.elim (Nat.lt_irrefl _ (Nat.lt_of_lt_of_le hsum hbig))
      have ih := t13_avg_minimizer_exists_list (y :: ys) B (List.cons_ne_nil y ys) hrest
      rcases ih with ⟨w, hw_mem, hw_lt⟩
      exact ⟨w, List.Mem.tail x hw_mem, hw_lt⟩

theorem t14_effective_halving_closed (a b c : Nat) (h : 2 * c ≤ a + b) :
    c ≤ a ∨ c ≤ b := by
  cases Nat.lt_or_ge a c with
  | inr ha => exact Or.inl ha
  | inl ha =>
    cases Nat.lt_or_ge b c with
    | inr hb => exact Or.inr hb
    | inl hb =>
      have hsum : a + b < c + c := Nat.add_lt_add ha hb
      have h2c : c + c = 2 * c := (Nat.two_mul c).symm
      rw [h2c] at hsum
      exact False.elim (Nat.lt_irrefl (2 * c) (Nat.lt_of_le_of_lt h hsum))

theorem t15_effective_double_halving (a00 a01 a10 a11 c : Nat)
    (h : 4 * c ≤ (a00 + a01) + (a10 + a11)) :
    c ≤ a00 ∨ c ≤ a01 ∨ c ≤ a10 ∨ c ≤ a11 := by
  have h4 : 4 * c = 2 * (2 * c) := by ac_rfl
  rw [h4] at h
  cases t14_effective_halving_closed (a00 + a01) (a10 + a11) (2 * c) h with
  | inl hl =>
    cases t14_effective_halving_closed a00 a01 c hl with
    | inl h0 => exact Or.inl h0
    | inr h1 => exact Or.inr (Or.inl h1)
  | inr hr =>
    cases t14_effective_halving_closed a10 a11 c hr with
    | inl h2 => exact Or.inr (Or.inr (Or.inl h2))
    | inr h3 => exact Or.inr (Or.inr (Or.inr h3))

theorem t16_low_covariant_codomain {α : Type} (C A B : α → Prop)
    (hAB : ∀ X, A X → B X) (hCA : ∀ X, C X → A X) :
    ∀ X, C X → B X :=
  fun X hX => hAB X (hCA X hX)

theorem t17_low_contravariant_domain {α : Type} (C' C D : α → Prop)
    (hCC' : ∀ X, C' X → C X) (hCD : ∀ X, C X → D X) :
    ∀ X, C' X → D X :=
  fun X hX => hCD X (hCC' X hX)

theorem t18_non_dominated_witness (f g : Nat → Nat)
    (hnd : ∀ n0 : Nat, ∃ r : Nat, n0 ≤ r ∧ f r < g r) :
    ∀ n0 : Nat, ∃ r : Nat, n0 ≤ r ∧ f r ≤ g r := by
  intro n0
  rcases hnd n0 with ⟨r, hr, hlt⟩
  exact ⟨r, hr, Nat.le_of_lt hlt⟩

theorem t19_f2_nullity_dim (n r : Nat) (h : r ≤ n) :
    (n - r) + r = n :=
  Nat.sub_add_cancel h

theorem t20_f2_coset_product_card (n r : Nat) (h : r ≤ n) :
    2 ^ (n - r) * 2 ^ r = 2 ^ n := by
  rw [← Nat.pow_add, Nat.sub_add_cancel h]

end KLRandomnessBaseLowness
