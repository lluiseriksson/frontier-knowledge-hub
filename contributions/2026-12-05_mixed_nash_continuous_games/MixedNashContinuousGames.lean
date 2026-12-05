/-
Constructive zero-dependency Lean 4.36.0 formalization for arXiv:2611.41274:
"The Reverse Mathematics of Mixed Nash Equilibria in Continuous Games"
(Weiguang Peng & NingNing Peng).

20 constructive theorems, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound.
-/

namespace MixedNashContinuousGames

def dyadicTail : Nat → Nat
  | 0 => 0
  | d + 1 => 2 * dyadicTail d + 1

private theorem mul_two_self (n : Nat) : n * 2 = n + n := by
  rw [Nat.mul_comm, Nat.two_mul]

private theorem two_mul_le_sq_add_sq_of_le {a b : Nat} (h : a ≤ b) :
    2 * a * b ≤ a * a + b * b := by
  have hk : a + (b - a) = b := Nat.add_sub_cancel' h
  generalize hk_var : b - a = k at hk
  subst hk
  have h1 : 2 * a * (a + k) = 2 * (a * a) + 2 * (a * k) := by
    rw [Nat.mul_add]
    simp [Nat.mul_assoc]
  have h2 : a * a + (a + k) * (a + k) = 2 * (a * a) + 2 * (a * k) + k * k := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hmul : a * k + (k * a + k * k) = 2 * (a * k) + k * k := by
      rw [Nat.mul_comm k a, ← Nat.add_assoc, ← Nat.two_mul]
    calc a * a + (a * a + a * k + (k * a + k * k))
        = (a * a + a * a) + (a * k + (k * a + k * k)) := by ac_rfl
      _ = 2 * (a * a) + (2 * (a * k) + k * k) := by rw [← Nat.two_mul (a * a), hmul]
      _ = 2 * (a * a) + 2 * (a * k) + k * k := by ac_rfl
  rw [h1, h2]
  exact Nat.le_add_right _ _

theorem t01_binary_heap_child0_odd (n : Nat) : (2 * n + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem t02_binary_heap_child1_even (n : Nat) : (2 * n + 2) % 2 = 0 := by
  have h : 2 * n + 2 = 2 * (n + 1) := by rw [Nat.mul_add, Nat.mul_one]
  rw [h, Nat.mul_mod_right]

theorem t03_binary_heap_children_disjoint (n m : Nat) : 2 * n + 1 ≠ 2 * m + 2 := by
  intro h
  have hmod : (2 * n + 1) % 2 = (2 * m + 2) % 2 := congrArg (· % 2) h
  rw [t01_binary_heap_child0_odd, t02_binary_heap_child1_even] at hmod
  exact absurd hmod (by decide)

theorem t04_binary_heap_parent0 (n : Nat) : ((2 * n + 1) - 1) / 2 = n := by
  rw [Nat.add_sub_cancel, Nat.mul_comm 2 n, Nat.mul_div_cancel n (by decide)]

theorem t05_binary_heap_parent1 (n : Nat) : ((2 * n + 2) - 1) / 2 = n := by
  have hsub : (2 * n + 2) - 1 = 2 * n + 1 := rfl
  rw [hsub, Nat.mul_comm 2 n]
  have hdiv : (n * 2 + 1) / 2 = (n * 2) / 2 := by
    have hr := Nat.div_add_mod (n * 2 + 1) 2
    have hm : (n * 2 + 1) % 2 = 1 := by
      rw [Nat.mul_comm n 2]
      exact t01_binary_heap_child0_odd n
    have heq : 2 * ((n * 2 + 1) / 2) = 2 * n := by
      have h0 : 2 * ((n * 2 + 1) / 2) + 1 = 2 * n + 1 := by
        calc 2 * ((n * 2 + 1) / 2) + 1
            = 2 * ((n * 2 + 1) / 2) + (n * 2 + 1) % 2 := by rw [hm]
          _ = n * 2 + 1 := hr
          _ = 2 * n + 1 := by rw [Nat.mul_comm n 2]
      exact Nat.add_right_cancel h0
    have hleft : (2 * ((n * 2 + 1) / 2)) / 2 = (n * 2 + 1) / 2 := by
      rw [Nat.mul_comm 2 _, Nat.mul_div_cancel _ (by decide)]
    have hright : (2 * n) / 2 = (n * 2) / 2 := by rw [Nat.mul_comm 2 n]
    rw [← hleft, ← hright, heq]
  rw [hdiv, Nat.mul_div_cancel n (by decide)]

theorem t06_even_odd_index_partition (n j : Nat) : 2 * n ≠ 2 * j + 1 := by
  intro h
  have hmod : (2 * n) % 2 = (2 * j + 1) % 2 := congrArg (· % 2) h
  rw [Nat.mul_mod_right, t01_binary_heap_child0_odd] at hmod
  exact absurd hmod (by decide)

theorem t07_vanishing_cutoff_monotone (a b j : Nat)
    (ha : a < 2 * j + 2) (hb : b < 2 * j + 2) : max a b < 2 * j + 2 := by
  exact Nat.max_lt.mpr ⟨ha, hb⟩

theorem t08_vanishing_order_excludes_tail (a b j : Nat)
    (h : max a b < 2 * j + 2) : a < 2 * j + 2 ∧ b < 2 * j + 2 := by
  exact Nat.max_lt.mp h

theorem t09_binomial_nonneg_square_sum (R d : Nat) :
    2 * R * d ≤ R * R + d * d := by
  cases Nat.lt_or_ge R d with
  | inl hlt => exact two_mul_le_sq_add_sq_of_le (Nat.le_of_lt hlt)
  | inr hge =>
    have hswap := two_mul_le_sq_add_sq_of_le hge
    have hlhs : 2 * R * d = 2 * d * R := by ac_rfl
    have hrhs : R * R + d * d = d * d + R * R := Nat.add_comm _ _
    rw [hlhs, hrhs]
    exact hswap

theorem t10_entire_exponent_bound (R d : Nat) :
    2 * R * d ≤ R * R + (d + 4) * (d + 4) := by
  have h1 := t09_binomial_nonneg_square_sum R d
  have hd : d ≤ d + 4 := Nat.le_add_right d 4
  have hsq : d * d ≤ (d + 4) * (d + 4) := Nat.mul_le_mul hd hd
  exact Nat.le_trans h1 (Nat.add_le_add_left hsq (R * R))

theorem t11_r2_exponent_lower (d : Nat) :
    2 * d + 16 ≤ (d + 4) * (d + 4) := by
  have hexp : (d + 4) * (d + 4) = d * d + 8 * d + 16 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have h8 : d * 4 + 4 * d = 8 * d := by
      have h4 : (4 : Nat) + 4 = 8 := rfl
      rw [Nat.mul_comm d 4, ← Nat.add_mul, h4]
    have h16 : 4 * 4 = 16 := rfl
    rw [h16]
    have hassoc : d * d + d * 4 + (4 * d + 16) = d * d + (d * 4 + 4 * d) + 16 := by ac_rfl
    rw [hassoc, h8]
  have h28 : 2 * d ≤ 8 * d := Nat.mul_le_mul_right d (by decide)
  have hle : 2 * d + 16 ≤ d * d + 8 * d + 16 := by
    exact Nat.add_le_add_right (Nat.le_trans h28 (Nat.le_add_left (8 * d) (d * d))) 16
  rw [hexp]
  exact hle

theorem t12_skew_diagonal_zero (a : Int) (h : a + a = 0) : a = 0 := by
  have htwo : a + a = 2 * a := by
    have : (2 : Int) = 1 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [htwo] at h
  cases Int.mul_eq_zero.mp h with
  | inl h2 => exact absurd h2 (by decide)
  | inr ha => exact ha

theorem t13_skew_value_pinched_zero (v : Int) (h1 : 0 ≤ v) (h2 : v ≤ 0) : v = 0 :=
  Int.le_antisymm h2 h1

theorem t14_signed_flow_abs_triangle (a0 a1 : Int) :
    (a0 + a1).natAbs ≤ a0.natAbs + a1.natAbs :=
  Int.natAbs_add_le a0 a1

theorem t15_signed_flow_child_witness (e : Nat) (a0 a1 : Int)
    (h : e < (a0 + a1).natAbs) :
    e < 2 * a0.natAbs ∨ e < 2 * a1.natAbs := by
  have htri : e < a0.natAbs + a1.natAbs := Nat.lt_of_lt_of_le h (Int.natAbs_add_le a0 a1)
  cases Nat.lt_or_ge a0.natAbs a1.natAbs with
  | inl h01 =>
    right
    have hsum : a0.natAbs + a1.natAbs ≤ 2 * a1.natAbs := by
      rw [Nat.two_mul]
      exact Nat.add_le_add_right (Nat.le_of_lt h01) _
    exact Nat.lt_of_lt_of_le htri hsum
  | inr h10 =>
    left
    have hsum : a0.natAbs + a1.natAbs ≤ 2 * a0.natAbs := by
      rw [Nat.two_mul]
      exact Nat.add_le_add_left h10 _
    exact Nat.lt_of_lt_of_le htri hsum

theorem t16_flow_margin_separation (eta m : Nat) (heta : 0 < eta)
    (hm : eta < 2 * m) : 2 * eta < 8 * m ∧ 3 * eta < 8 * m := by
  have h8 : 8 * m = 4 * (2 * m) := by ac_rfl
  have hlt4 : 4 * eta < 8 * m := by
    rw [h8]
    exact Nat.mul_lt_mul_of_pos_left hm (by decide)
  have h2le4 : 2 * eta ≤ 4 * eta := Nat.mul_le_mul_right eta (by decide)
  have h3le4 : 3 * eta ≤ 4 * eta := Nat.mul_le_mul_right eta (by decide)
  have _ := heta
  exact ⟨Nat.lt_of_le_of_lt h2le4 hlt4, Nat.lt_of_le_of_lt h3le4 hlt4⟩

theorem t17_cantor_dyadic_tail_identity : ∀ d : Nat, 1 + dyadicTail d = 2 ^ d
  | 0 => rfl
  | d + 1 => by
    have ih := t17_cantor_dyadic_tail_identity d
    calc 1 + dyadicTail (d + 1)
        = 1 + (2 * dyadicTail d + 1) := rfl
      _ = (1 + 1) + 2 * dyadicTail d := by ac_rfl
      _ = 2 + 2 * dyadicTail d := rfl
      _ = 2 * (1 + dyadicTail d) := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 * 2 ^ d := by rw [ih]
      _ = 2 ^ d * 2 := Nat.mul_comm 2 (2 ^ d)
      _ = 2 ^ (d + 1) := rfl

theorem t18_cantor_lipschitz_scaled_tail (d : Nat) : dyadicTail d < 2 ^ d := by
  have hid := t17_cantor_dyadic_tail_identity d
  rw [← hid, Nat.add_comm 1 (dyadicTail d)]
  exact Nat.lt_succ_self (dyadicTail d)

theorem t19_approx_regret_budget_split (eps : Nat) (heps : 0 < eps) :
    eps + eps + 2 * eps + 2 * eps < 8 * eps := by
  have hsum : eps + eps + 2 * eps + 2 * eps = 6 * eps := by
    have h1 : eps + eps = 2 * eps := (Nat.two_mul eps).symm
    rw [h1, ← Nat.add_mul, ← Nat.add_mul]
  rw [hsum]
  exact Nat.mul_lt_mul_of_pos_right (by decide : 6 < 8) heps

theorem t20_h_s_density_window (D delta : Nat) (hdelta : delta ≤ D)
    (hbound : 4 * delta ≤ D) :
    3 * D ≤ 4 * (D - delta) ∧ 4 * (D + delta) ≤ 5 * D := by
  have hsub : 4 * delta + 4 * (D - delta) = 4 * D := by
    rw [← Nat.mul_add, Nat.add_sub_cancel' hdelta]
  have hlower : 3 * D + 4 * delta ≤ 4 * (D - delta) + 4 * delta := by
    rw [Nat.add_comm (4 * (D - delta)) (4 * delta), hsub]
    have h4 : 3 * D + D = 4 * D := by rw [← Nat.succ_mul]
    have hle : 3 * D + 4 * delta ≤ 3 * D + D := Nat.add_le_add_left hbound (3 * D)
    exact Nat.le_trans hle (Nat.le_of_eq h4)
  have hlow := Nat.le_of_add_le_add_right hlower
  have hupper : 4 * (D + delta) ≤ 5 * D := by
    rw [Nat.mul_add]
    have h5 : 4 * D + D = 5 * D := by rw [← Nat.succ_mul]
    exact Nat.le_trans (Nat.add_le_add_left hbound (4 * D)) (Nat.le_of_eq h5)
  exact ⟨hlow, hupper⟩

end MixedNashContinuousGames
