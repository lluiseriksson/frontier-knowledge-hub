/- Cycle #485: arXiv:2602.19602 (Hieronymi-Reitmeir-Wang)
   Axiomatizations of Presburger Arithmetic With Predicates For Powers
   20 constructive zero-axiom Lean 4.36.0 theorems. -/

namespace PresburgerPowersAxioms

theorem t01_pow_eq_one_iff (k r : Nat) (hk : 2 ≤ k) : k ^ r = 1 ↔ r = 0 := by
  constructor
  · intro h
    cases r with
    | zero => rfl
    | succ r' =>
      have hkpos : 0 < k := Nat.lt_of_lt_of_le (by decide : 0 < 2) hk
      have hpos : 1 ≤ k ^ r' := Nat.one_le_pow r' k hkpos
      have hge : 2 ≤ k ^ (r' + 1) := by
        rw [Nat.pow_succ]
        calc
          2 = 1 * 2 := by decide
          _ ≤ k ^ r' * k := Nat.mul_le_mul hpos hk
      exact absurd h (Nat.ne_of_gt (Nat.lt_of_lt_of_le (by decide : 1 < 2) hge))
  · intro h
    subst h
    simp

theorem t02_dvd_pred_pow_base (a t : Nat) (ha : 1 ≤ a) : (a - 1) ∣ (a ^ t - 1) := by
  induction t with
  | zero => simp
  | succ t ih =>
    rcases ih with ⟨q, hq⟩
    have hpow : 1 ≤ a ^ t := Nat.one_le_pow t a ha
    refine ⟨q * a + 1, ?_⟩
    calc
      a ^ (t + 1) - 1 = a ^ t * a - 1 := by rw [Nat.pow_succ]
      _ = (a ^ t - 1 + 1) * a - 1 := by
        have : a ^ t - 1 + 1 = a ^ t := Nat.sub_add_cancel hpow
        rw [this]
      _ = (a ^ t - 1) * a + (a - 1) := by
        rw [Nat.add_mul, Nat.one_mul, Nat.add_sub_assoc ha]
      _ = ((a - 1) * q) * a + (a - 1) := by rw [hq]
      _ = (a - 1) * (q * a + 1) := by
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]

theorem t03_dependence_forward (k m t : Nat) (hk : 1 ≤ k) :
    (k ^ m - 1) ∣ (k ^ (m * t) - 1) := by
  rw [Nat.pow_mul]
  exact t02_dvd_pred_pow_base (k ^ m) t (Nat.one_le_pow m k hk)

theorem t04_pow_lt_of_lt (k a b : Nat) (hk : 2 ≤ k) (hab : a < b) : k ^ a < k ^ b := by
  have hkpos : 0 < k := Nat.lt_of_lt_of_le (by decide : 0 < 2) hk
  induction b generalizing a with
  | zero => exact absurd hab (Nat.not_lt_zero a)
  | succ b ih =>
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hab) with
    | inl hlt =>
      have h1 : k ^ a < k ^ b := ih a hlt
      have hpos : 1 ≤ k ^ b := Nat.one_le_pow b k hkpos
      have hstep : k ^ b < k ^ (b + 1) := by
        rw [Nat.pow_succ]
        calc
          k ^ b = k ^ b * 1 := (Nat.mul_one _).symm
          _ < k ^ b * 2 := Nat.mul_lt_mul_of_pos_left (by decide) hpos
          _ ≤ k ^ b * k := Nat.mul_le_mul_left (k ^ b) hk
      exact Nat.lt_trans h1 hstep
    | inr heq =>
      subst heq
      have hpos : 1 ≤ k ^ a := Nat.one_le_pow a k hkpos
      rw [Nat.pow_succ]
      calc
        k ^ a = k ^ a * 1 := (Nat.mul_one _).symm
        _ < k ^ a * 2 := Nat.mul_lt_mul_of_pos_left (by decide) hpos
        _ ≤ k ^ a * k := Nat.mul_le_mul_left (k ^ a) hk

theorem t05_dependence_remainder_iff (k m r : Nat) (hk : 2 ≤ k) (hrm : r < m) :
    ((k ^ m - 1) ∣ (k ^ r - 1)) ↔ r = 0 := by
  have hkpos : 0 < k := Nat.lt_of_lt_of_le (by decide : 0 < 2) hk
  constructor
  · intro hdvd
    cases r with
    | zero => rfl
    | succ r' =>
      have hlt : k ^ (r' + 1) < k ^ m := t04_pow_lt_of_lt k (r' + 1) m hk hrm
      have hpos : 1 ≤ k ^ r' := Nat.one_le_pow r' k hkpos
      have hge2 : 2 ≤ k ^ (r' + 1) := by
        rw [Nat.pow_succ]
        calc
          2 = 1 * 2 := by decide
          _ ≤ k ^ r' * k := Nat.mul_le_mul hpos hk
      have hpos_diff : 0 < k ^ (r' + 1) - 1 := Nat.sub_pos_of_lt hge2
      have hle : k ^ m - 1 ≤ k ^ (r' + 1) - 1 := Nat.le_of_dvd hpos_diff hdvd
      have hlt_diff : k ^ (r' + 1) - 1 < k ^ m - 1 :=
        Nat.sub_lt_sub_right (Nat.le_trans (by decide : 1 ≤ 2) hge2) hlt
      exact absurd hle (Nat.not_le_of_gt hlt_diff)
  · intro hr
    subst hr
    simp

theorem t06_example_two_pow_gap (a b : Nat) (h1 : 2 ^ a < 2 ^ b) (h2 : 2 ^ b < 4 * 2 ^ a) :
    b = a + 1 := by
  have hab : a < b := by
    cases Nat.lt_or_ge a b with
    | inl h => exact h
    | inr hge =>
      cases Nat.eq_or_lt_of_le hge with
      | inl heq => subst heq; exact absurd h1 (Nat.lt_irrefl _)
      | inr hgt =>
        have hbad : 2 ^ b < 2 ^ a := t04_pow_lt_of_lt 2 b a (by decide) hgt
        exact absurd (Nat.lt_trans h1 hbad) (Nat.lt_irrefl _)
  cases Nat.eq_or_lt_of_le hab with
  | inl heq => exact heq.symm
  | inr hlt =>
    have hpow : 2 ^ (a + 2) ≤ 2 ^ b := by
      cases Nat.eq_or_lt_of_le hlt with
      | inl heq => subst heq; exact Nat.le_refl _
      | inr hgt => exact Nat.le_of_lt (t04_pow_lt_of_lt 2 (a + 2) b (by decide) hgt)
    have hfour : 4 * 2 ^ a = 2 ^ (a + 2) := by
      rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm (2 ^ a) 4]
    rw [← hfour] at hpow
    exact absurd hpow (Nat.not_le_of_gt h2)

theorem t07_two_pow_mod3_dichotomy (a : Nat) : 2 ^ a % 3 = 1 ∨ 2 ^ a % 3 = 2 := by
  induction a with
  | zero => left; decide
  | succ a ih =>
    rw [Nat.pow_succ, Nat.mul_mod]
    cases ih with
    | inl h => right; rw [h]
    | inr h => left; rw [h]

theorem t08_example_two_pow_pair_mod3 (a b : Nat)
    (h1 : 2 ^ a < 2 ^ b) (h2 : 2 ^ b < 4 * 2 ^ a) :
    (2 ^ a % 3 = 1 ∧ 2 ^ b % 3 = 2) ∨ (2 ^ a % 3 = 2 ∧ 2 ^ b % 3 = 1) := by
  have hb : b = a + 1 := t06_example_two_pow_gap a b h1 h2
  subst hb
  cases t07_two_pow_mod3_dichotomy a with
  | inl h =>
    left
    refine ⟨h, ?_⟩
    rw [Nat.pow_succ, Nat.mul_mod, h]
  | inr h =>
    right
    refine ⟨h, ?_⟩
    rw [Nat.pow_succ, Nat.mul_mod, h]

theorem t09_pow_strict_mono_iff (l a b : Nat) (hl : 2 ≤ l) : l ^ a < l ^ b ↔ a < b := by
  constructor
  · intro hpow
    cases Nat.lt_or_ge a b with
    | inl h => exact h
    | inr hge =>
      cases Nat.eq_or_lt_of_le hge with
      | inl heq => subst heq; exact absurd hpow (Nat.lt_irrefl _)
      | inr hgt =>
        have hbad : l ^ b < l ^ a := t04_pow_lt_of_lt l b a hl hgt
        exact absurd (Nat.lt_trans hpow hbad) (Nat.lt_irrefl _)
  · exact t04_pow_lt_of_lt l a b hl

private theorem mul_lt_cancel_right_c (a b c : Nat) (h : a * c < b * c) : a < b := by
  cases Nat.lt_or_ge a b with
  | inl hlt => exact hlt
  | inr hge => exact absurd (Nat.mul_le_mul_right c hge) (Nat.not_le_of_gt h)

theorem t10_archimedean_unique_bracket (l alpha x n1 n2 : Nat)
    (hl : 2 ≤ l)
    (h1a : l ^ n1 * alpha ≤ x) (h1b : x < l ^ (n1 + 1) * alpha)
    (h2a : l ^ n2 * alpha ≤ x) (h2b : x < l ^ (n2 + 1) * alpha) :
    n1 = n2 := by
  have hlt12 : l ^ n1 * alpha < l ^ (n2 + 1) * alpha := Nat.lt_of_le_of_lt h1a h2b
  have hlt21 : l ^ n2 * alpha < l ^ (n1 + 1) * alpha := Nat.lt_of_le_of_lt h2a h1b
  have hp1 : l ^ n1 < l ^ (n2 + 1) := mul_lt_cancel_right_c _ _ _ hlt12
  have hp2 : l ^ n2 < l ^ (n1 + 1) := mul_lt_cancel_right_c _ _ _ hlt21
  have ha1 : n1 ≤ n2 := Nat.le_of_lt_succ ((t09_pow_strict_mono_iff l n1 (n2 + 1) hl).mp hp1)
  have ha2 : n2 ≤ n1 := Nat.le_of_lt_succ ((t09_pow_strict_mono_iff l n2 (n1 + 1) hl).mp hp2)
  exact Nat.le_antisymm ha1 ha2

theorem t11_pow_mod_period (a e m q r : Nat) (hm : 1 ≤ m) (hord : a ^ e % m = 1) :
    a ^ (e * q + r) % m = a ^ r % m := by
  cases Nat.eq_or_lt_of_le hm with
  | inl hm1 =>
    subst hm1
    rw [Nat.mod_one, Nat.mod_one]
  | inr hm2 =>
    rw [Nat.pow_add, Nat.pow_mul, Nat.mul_mod, Nat.pow_mod, hord]
    rw [Nat.one_pow, Nat.mod_eq_of_lt hm2, Nat.one_mul, Nat.mod_mod]

theorem t12_carmichael_mod8_odd_sq (x : Nat) (hodd : x % 2 = 1) : x ^ 2 % 8 = 1 := by
  have hmod2 : (x % 4) % 2 = 1 := by
    rw [← hodd]
    have hdiv := (Nat.div_add_mod x 4).symm
    have h4 : 4 * (x / 4) = 2 * (2 * (x / 4)) := by rw [← Nat.mul_assoc]
    conv => rhs; rw [hdiv, h4]
    rw [Nat.mul_add_mod]
  have hm4 : x % 4 < 4 := Nat.mod_lt x (by decide)
  have hdiv : x = 4 * (x / 4) + x % 4 := (Nat.div_add_mod x 4).symm
  revert hmod2 hm4 hdiv
  match x % 4 with
  | 0 => intro hmod2; exact absurd hmod2 (by decide)
  | 1 =>
    intro _ _ hdiv
    rw [hdiv]
    generalize x / 4 = q
    have hexp : (4 * q + 1) ^ 2 = 1 + 8 * (2 * q * q + q) := by
      rw [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul]
      have ha : 4 * q * (4 * q) = 8 * (2 * q * q) := by
        calc
          4 * q * (4 * q) = 4 * (q * (4 * q)) := Nat.mul_assoc 4 q (4 * q)
          _ = 4 * (4 * (q * q)) := by rw [Nat.mul_left_comm q 4 q]
          _ = 16 * (q * q) := by rw [← Nat.mul_assoc]
          _ = (8 * 2) * (q * q) := rfl
          _ = 8 * (2 * (q * q)) := Nat.mul_assoc 8 2 (q * q)
          _ = 8 * (2 * q * q) := by rw [← Nat.mul_assoc 2 q q]
      have hb : 4 * q + 4 * q = 8 * q := by
        calc 4 * q + 4 * q = (4 + 4) * q := (Nat.add_mul 4 4 q).symm
        _ = 8 * q := rfl
      calc
        4 * q * (4 * q) + 4 * q + (4 * q + 1)
            = 4 * q * (4 * q) + (4 * q + 4 * q) + 1 := by
          rw [Nat.add_assoc (4 * q * (4 * q)) (4 * q) (4 * q + 1),
              ← Nat.add_assoc (4 * q) (4 * q) 1,
              ← Nat.add_assoc (4 * q * (4 * q))]
        _ = 8 * (2 * q * q) + 8 * q + 1 := by rw [ha, hb]
        _ = 8 * (2 * q * q + q) + 1 := by rw [Nat.mul_add]
        _ = 1 + 8 * (2 * q * q + q) := Nat.add_comm _ 1
    rw [hexp, Nat.add_mul_mod_self_left]
  | 2 => intro hmod2; exact absurd hmod2 (by decide)
  | 3 =>
    intro _ _ hdiv
    rw [hdiv]
    generalize x / 4 = q
    have hexp : (4 * q + 3) ^ 2 = 1 + 8 * (2 * q * q + 3 * q + 1) := by
      rw [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have ha : 4 * q * (4 * q) = 8 * (2 * q * q) := by
        calc
          4 * q * (4 * q) = 4 * (q * (4 * q)) := Nat.mul_assoc 4 q (4 * q)
          _ = 4 * (4 * (q * q)) := by rw [Nat.mul_left_comm q 4 q]
          _ = 16 * (q * q) := by rw [← Nat.mul_assoc]
          _ = (8 * 2) * (q * q) := rfl
          _ = 8 * (2 * (q * q)) := Nat.mul_assoc 8 2 (q * q)
          _ = 8 * (2 * q * q) := by rw [← Nat.mul_assoc 2 q q]
      have hb : 4 * q * 3 + 3 * (4 * q) = 8 * (3 * q) := by
        calc
          4 * q * 3 + 3 * (4 * q) = 12 * q + 12 * q := by
            rw [Nat.mul_comm (4 * q) 3, ← Nat.mul_assoc 3 4 q]
          _ = (12 + 12) * q := (Nat.add_mul 12 12 q).symm
          _ = 24 * q := rfl
          _ = 8 * (3 * q) := by rw [← Nat.mul_assoc]
      calc
        4 * q * (4 * q) + 4 * q * 3 + (3 * (4 * q) + 3 * 3)
            = 4 * q * (4 * q) + (4 * q * 3 + 3 * (4 * q)) + (8 + 1) := by
          rw [Nat.add_assoc (4 * q * (4 * q)) (4 * q * 3),
              ← Nat.add_assoc (4 * q * 3) (3 * (4 * q)),
              ← Nat.add_assoc (4 * q * (4 * q))]
        _ = 8 * (2 * q * q) + 8 * (3 * q) + 8 + 1 := by
          rw [ha, hb, ← Nat.add_assoc]
        _ = 8 * (2 * q * q + 3 * q + 1) + 1 := by
          rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
        _ = 1 + 8 * (2 * q * q + 3 * q + 1) := Nat.add_comm _ 1
    rw [hexp, Nat.add_mul_mod_self_left]
  | k + 4 => intro _ hm4; exact absurd hm4 (Nat.not_lt_of_ge (Nat.le_add_left 4 k))

theorem t13_two_pow_mod60_carmichael (t : Nat) : 2 ^ (t + 6) % 60 = 2 ^ (t + 2) % 60 := by
  have hexp : 2 ^ (t + 6) = 2 ^ (t + 2) + 60 * 2 ^ t := by
    calc
      2 ^ (t + 6) = 2 ^ ((t + 2) + 4) := by rw [Nat.add_assoc]
      _ = 2 ^ (t + 2) * (1 + 15) := by rw [Nat.pow_add]
      _ = 2 ^ (t + 2) + 2 ^ (t + 2) * 15 := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 ^ (t + 2) + (2 ^ t * 4) * 15 := by rw [Nat.pow_add]
      _ = 2 ^ (t + 2) + 60 * 2 ^ t := by rw [Nat.mul_assoc (2 ^ t) 4 15, Nat.mul_comm (2 ^ t) 60]
  rw [hexp, Nat.add_mul_mod_self_left]

theorem t14_three_pow_mod16_period4 (b : Nat) :
    3 ^ b % 16 = 3 ^ (b % 4) % 16 := by
  have hdiv : b = 4 * (b / 4) + b % 4 := (Nat.div_add_mod b 4).symm
  conv => lhs; rw [hdiv]
  exact t11_pow_mod_period 3 4 16 (b / 4) (b % 4) (by decide) (by decide)

private theorem pow_three_ge_9 (b : Nat) : 9 ≤ 3 ^ (b + 2) := by
  have hp : 1 ≤ 3 ^ b := Nat.one_le_pow b 3 (by decide)
  rw [Nat.pow_succ, Nat.pow_succ]
  calc
    9 = 1 * 9 := by decide
    _ ≤ 3 ^ b * (3 * 3) := Nat.mul_le_mul hp (by decide)
    _ = 3 ^ b * 3 * 3 := (Nat.mul_assoc _ _ _).symm

private theorem pow_three_ge_27 (b : Nat) : 27 ≤ 3 ^ (b + 3) := by
  have hp : 1 ≤ 3 ^ b := Nat.one_le_pow b 3 (by decide)
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ]
  calc
    27 = 1 * 27 := by decide
    _ ≤ 3 ^ b * (3 * 3 * 3) := Nat.mul_le_mul hp (by decide)
    _ = 3 ^ b * 3 * 3 * 3 := by rw [← Nat.mul_assoc, ← Nat.mul_assoc]

theorem t15_mann_3b_minus_2a_complete (a b : Nat) (heq : 3 ^ b = 2 ^ a + 1) :
    (a = 1 ∧ b = 1) ∨ (a = 3 ∧ b = 2) := by
  cases Nat.lt_or_ge a 4 with
  | inl ha4 =>
    cases a with
    | zero =>
      simp only [Nat.pow_zero] at heq
      cases b with
      | zero => simp at heq
      | succ b' =>
        have h3 : 3 ≤ 3 ^ (b' + 1) := by
          have hp : 1 ≤ 3 ^ b' := Nat.one_le_pow b' 3 (by decide)
          rw [Nat.pow_succ]
          calc 3 = 1 * 3 := by decide
          _ ≤ 3 ^ b' * 3 := Nat.mul_le_mul_right 3 hp
        rw [heq] at h3
        exact absurd h3 (by decide)
    | succ a1 =>
      cases a1 with
      | zero =>
        left
        refine ⟨rfl, ?_⟩
        have h3eq : 2 ^ 1 + 1 = 3 := rfl
        rw [h3eq] at heq
        cases b with
        | zero => simp at heq
        | succ b1 =>
          cases b1 with
          | zero => rfl
          | succ b2 =>
            have h9 := pow_three_ge_9 b2
            rw [heq] at h9
            exact absurd h9 (by decide)
      | succ a2 =>
        cases a2 with
        | zero =>
          have h5 : 2 ^ 2 + 1 = 5 := rfl
          rw [h5] at heq
          cases b with
          | zero => simp at heq
          | succ b1 =>
            cases b1 with
            | zero => simp at heq
            | succ b2 =>
              have h9 := pow_three_ge_9 b2
              rw [heq] at h9
              exact absurd h9 (by decide)
        | succ a3 =>
          cases a3 with
          | zero =>
            right
            refine ⟨rfl, ?_⟩
            have h9eq : 2 ^ 3 + 1 = 9 := rfl
            rw [h9eq] at heq
            cases b with
            | zero => simp at heq
            | succ b1 =>
              cases b1 with
              | zero => simp at heq
              | succ b2 =>
                cases b2 with
                | zero => rfl
                | succ b3 =>
                  have h27 := pow_three_ge_27 b3
                  rw [heq] at h27
                  exact absurd h27 (by decide)
          | succ a4 =>
            have hge4 : 4 ≤ a4 + 4 := Nat.le_add_left 4 a4
            exact absurd ha4 (Nat.not_lt_of_ge hge4)
  | inr hge4 =>
    have hsplit : a = 4 + (a - 4) := (Nat.add_sub_of_le hge4).symm
    have h2a16 : 2 ^ a % 16 = 0 := by
      rw [hsplit, Nat.pow_add]
      have h16 : (2 ^ 4 : Nat) = 16 := by decide
      rw [h16]
      exact Nat.mul_mod_right 16 (2 ^ (a - 4))
    have h3b16 : 3 ^ b % 16 = 1 := by
      rw [heq, Nat.add_mod, h2a16]
    rw [t14_three_pow_mod16_period4] at h3b16
    have hb4 : b % 4 = 0 := by
      have hm : b % 4 < 4 := Nat.mod_lt b (by decide)
      revert h3b16 hm
      match b % 4 with
      | 0 => intros; rfl
      | 1 => intro h; exact absurd h (by decide)
      | 2 => intro h; exact absurd h (by decide)
      | 3 => intro h; exact absurd h (by decide)
      | k + 4 => intro _ hm; exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 4 k))
    have hbdiv : b = 4 * (b / 4) := by
      have h0 := (Nat.div_add_mod b 4).symm
      rwa [hb4, Nat.add_zero] at h0
    have h3b5 : 3 ^ b % 5 = 1 := by
      conv => lhs; rw [hbdiv]
      exact t11_pow_mod_period 3 4 5 (b / 4) 0 (by decide) (by decide)
    have h2a5 : (2 ^ a + 1) % 5 = 1 := by rwa [← heq]
    have hper : 2 ^ a % 5 = 2 ^ (a % 4) % 5 := by
      have ha_split : a = 4 * (a / 4) + a % 4 := (Nat.div_add_mod a 4).symm
      conv => lhs; rw [ha_split]
      exact t11_pow_mod_period 2 4 5 (a / 4) (a % 4) (by decide) (by decide)
    rw [Nat.add_mod, hper] at h2a5
    have hma : a % 4 < 4 := Nat.mod_lt a (by decide)
    revert h2a5 hma
    match a % 4 with
    | 0 => intro h _; exact absurd h (by decide)
    | 1 => intro h _; exact absurd h (by decide)
    | 2 => intro h _; exact absurd h (by decide)
    | 3 => intro h _; exact absurd h (by decide)
    | k + 4 => intro _ hm; exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 4 k))

theorem t16_two_pow_mod9_period6 (a : Nat) :
    2 ^ a % 9 = 2 ^ (a % 6) % 9 := by
  have hdiv : a = 6 * (a / 6) + a % 6 := (Nat.div_add_mod a 6).symm
  conv => lhs; rw [hdiv]
  exact t11_pow_mod_period 2 6 9 (a / 6) (a % 6) (by decide) (by decide)

private theorem pow_two_ge_4 (a : Nat) : 4 ≤ 2 ^ (a + 2) := by
  have hp : 1 ≤ 2 ^ a := Nat.one_le_pow a 2 (by decide)
  rw [Nat.pow_succ, Nat.pow_succ]
  calc
    4 = 1 * 4 := by decide
    _ ≤ 2 ^ a * (2 * 2) := Nat.mul_le_mul hp (by decide)
    _ = 2 ^ a * 2 * 2 := (Nat.mul_assoc _ _ _).symm

private theorem pow_two_ge_8 (a : Nat) : 8 ≤ 2 ^ (a + 3) := by
  have hp : 1 ≤ 2 ^ a := Nat.one_le_pow a 2 (by decide)
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ]
  calc
    8 = 1 * 8 := by decide
    _ ≤ 2 ^ a * (2 * 2 * 2) := Nat.mul_le_mul hp (by decide)
    _ = 2 ^ a * 2 * 2 * 2 := by rw [← Nat.mul_assoc, ← Nat.mul_assoc]

theorem t17_mann_2a_minus_3b_complete (a b : Nat) (heq : 2 ^ a = 3 ^ b + 1) :
    (a = 1 ∧ b = 0) ∨ (a = 2 ∧ b = 1) := by
  cases Nat.lt_or_ge b 2 with
  | inl hb2 =>
    cases b with
    | zero =>
      left
      refine ⟨?_, rfl⟩
      simp only [Nat.pow_zero] at heq
      cases a with
      | zero => simp at heq
      | succ a1 =>
        cases a1 with
        | zero => rfl
        | succ a2 =>
          have h4 := pow_two_ge_4 a2
          rw [heq] at h4
          exact absurd h4 (by decide)
    | succ b1 =>
      cases b1 with
      | zero =>
        right
        refine ⟨?_, rfl⟩
        have h4eq : 3 ^ 1 + 1 = 4 := rfl
        rw [h4eq] at heq
        cases a with
        | zero => simp at heq
        | succ a1 =>
          cases a1 with
          | zero => simp at heq
          | succ a2 =>
            cases a2 with
            | zero => rfl
            | succ a3 =>
              have h8 := pow_two_ge_8 a3
              rw [heq] at h8
              exact absurd h8 (by decide)
      | succ b2 =>
        exact absurd hb2 (Nat.not_lt_of_ge (Nat.le_add_left 2 b2))
  | inr hge2 =>
    have hsplit : b = 2 + (b - 2) := (Nat.add_sub_of_le hge2).symm
    have h3b9 : 3 ^ b % 9 = 0 := by
      rw [hsplit, Nat.pow_add]
      have h9 : (3 ^ 2 : Nat) = 9 := by decide
      rw [h9]
      exact Nat.mul_mod_right 9 (3 ^ (b - 2))
    have h2a9 : 2 ^ a % 9 = 1 := by
      rw [heq, Nat.add_mod, h3b9]
    rw [t16_two_pow_mod9_period6] at h2a9
    have ha6 : a % 6 = 0 := by
      have hm : a % 6 < 6 := Nat.mod_lt a (by decide)
      revert h2a9 hm
      match a % 6 with
      | 0 => intros; rfl
      | 1 => intro h; exact absurd h (by decide)
      | 2 => intro h; exact absurd h (by decide)
      | 3 => intro h; exact absurd h (by decide)
      | 4 => intro h; exact absurd h (by decide)
      | 5 => intro h; exact absurd h (by decide)
      | k + 6 => intro _ hm; exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 6 k))
    have hadiv : a = 6 * (a / 6) := by
      have h0 := (Nat.div_add_mod a 6).symm
      rwa [ha6, Nat.add_zero] at h0
    have h2a7 : 2 ^ a % 7 = 1 := by
      conv => lhs; rw [hadiv]
      exact t11_pow_mod_period 2 6 7 (a / 6) 0 (by decide) (by decide)
    have h3b7 : (3 ^ b + 1) % 7 = 1 := by rwa [← heq]
    have hper : 3 ^ b % 7 = 3 ^ (b % 6) % 7 := by
      have hb_split : b = 6 * (b / 6) + b % 6 := (Nat.div_add_mod b 6).symm
      conv => lhs; rw [hb_split]
      exact t11_pow_mod_period 3 6 7 (b / 6) (b % 6) (by decide) (by decide)
    rw [Nat.add_mod, hper] at h3b7
    have hmb : b % 6 < 6 := Nat.mod_lt b (by decide)
    revert h3b7 hmb
    match b % 6 with
    | 0 => intro h _; exact absurd h (by decide)
    | 1 => intro h _; exact absurd h (by decide)
    | 2 => intro h _; exact absurd h (by decide)
    | 3 => intro h _; exact absurd h (by decide)
    | 4 => intro h _; exact absurd h (by decide)
    | 5 => intro h _; exact absurd h (by decide)
    | k + 6 => intro _ hm; exact absurd hm (Nat.not_lt_of_ge (Nat.le_add_left 6 k))

theorem t18_at_most_one_cancellation (b1 b2 k1 k2 : Nat)
    (hb1 : 1 ≤ b1) (hb2 : 1 ≤ b2) (hk : k1 < k2) :
    0 < b1 * b2 * (k2 - k1) := by
  have hkpos : 0 < k2 - k1 := Nat.sub_pos_of_lt hk
  exact Nat.mul_pos (Nat.mul_pos hb1 hb2) hkpos

theorem t19_kronecker_log2_3_brackets :
    2 ^ 1 < 3 ^ 1 ∧ 3 ^ 1 < 2 ^ 2 ∧
    2 ^ 3 < 3 ^ 2 ∧ 3 ^ 2 < 2 ^ 4 ∧
    3 ^ 3 < 2 ^ 5 ∧ 3 ^ 5 < 2 ^ 8 ∧
    2 ^ 19 < 3 ^ 12 ∧ 3 ^ 41 < 2 ^ 65 ∧
    2 ^ 84 < 3 ^ 53 := by
  decide

theorem t20_smallness_doubling_sparse (l n r : Nat) (hl : 2 ≤ l) (hr : 1 ≤ r) :
    l ^ n * r < l ^ (n + 1) * r := by
  have hp : l ^ n < l ^ (n + 1) := t04_pow_lt_of_lt l n (n + 1) hl (Nat.lt_succ_self n)
  exact Nat.mul_lt_mul_of_pos_right hp hr

end PresburgerPowersAxioms
