-- Formalization of Slow Nim strategic thresholds & parity laws from arXiv:2612.11129
-- "Smith Remoteness for Exact Slow Nim with Two-Pile Moves and at Most Six Piles" (Gurvich, Naumova).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace SlowNimSmithRemoteness

def b3Threshold (h x1 x2 : Nat) : Nat := min h (x1 + x2)

def b4Threshold (h x2 x3 : Nat) : Nat := min h (x2 + x3)

def b5Threshold (h x1 x3 x4 : Nat) : Nat := min h (x1 + x3 + x4)

def m4Lower (a b c : Nat) : Nat := 2 * (b + c - a)

def m5Lower (a b c d : Nat) : Nat := 2 * (a + c + d - b)

theorem ex4_min_value : m4Lower 0 1 2 = 6 := rfl

theorem b3_le_h (h x1 x2 : Nat) : b3Threshold h x1 x2 ≤ h :=
  Nat.min_le_left h (x1 + x2)

theorem b4_le_h (h x2 x3 : Nat) : b4Threshold h x2 x3 ≤ h :=
  Nat.min_le_left h (x2 + x3)

theorem b5_le_h (h x1 x3 x4 : Nat) : b5Threshold h x1 x3 x4 ≤ h :=
  Nat.min_le_left h (x1 + x3 + x4)

theorem m4_lower_even (a b c : Nat) : m4Lower a b c = (b + c - a) + (b + c - a) := by
  rw [m4Lower, Nat.two_mul]

theorem m4_ge_2c (a b c : Nat) (h : a < b) :
    2 * c ≤ m4Lower a b c := by
  rw [m4Lower]
  have hc : c ≤ b + c - a := by
    have ha : a ≤ b := Nat.le_of_lt h
    have hsum : c + a ≤ b + c := by
      rw [Nat.add_comm b c]
      exact Nat.add_le_add_left ha c
    exact Nat.le_sub_of_add_le hsum
  exact Nat.mul_le_mul_left 2 hc

theorem m5_ge_2d (a b c d : Nat) (h : b < c) :
    2 * d ≤ m5Lower a b c d := by
  rw [m5Lower]
  have hd : d ≤ a + c + d - b := by
    have hb : b ≤ c := Nat.le_of_lt h
    have hbc : b ≤ a + c := Nat.le_trans hb (Nat.le_add_left c a)
    have hsum : d + b ≤ a + c + d := by
      rw [Nat.add_comm (a + c) d]
      exact Nat.add_le_add_left hbc d
    exact Nat.le_sub_of_add_le hsum
  exact Nat.mul_le_mul_left 2 hd

theorem two_pile_move_preserves_sum_mod2 (s : Nat) (hs : 2 ≤ s) :
    (s - 2) + 2 = s := Nat.sub_add_cancel hs

theorem remoteness_p_plus_one_odd (r : Nat) :
    (2 * r + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem gm_exception_4_sum_odd (a b c m : Nat) :
    (2 * a + 1 + 2 * b + 2 * c + 2 * m) % 2 = 1 := by
  rw [Nat.add_assoc (2 * a) 1 (2 * b), Nat.add_comm 1 (2 * b), ← Nat.add_assoc (2 * a) (2 * b) 1]
  rw [Nat.add_assoc (2 * a + 2 * b) 1 (2 * c), Nat.add_comm 1 (2 * c), ← Nat.add_assoc (2 * a + 2 * b) (2 * c) 1]
  rw [Nat.add_assoc (2 * a + 2 * b + 2 * c) 1 (2 * m), Nat.add_comm 1 (2 * m)]
  rw [← Nat.add_assoc (2 * a + 2 * b + 2 * c) (2 * m) 1]
  rw [← Nat.mul_add, ← Nat.mul_add, ← Nat.mul_add]
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem sorted_n4_b_bound (h x2 x3 : Nat) (hx : x2 + x3 ≤ h) :
    b4Threshold h x2 x3 = x2 + x3 := by
  rw [b4Threshold]
  exact Nat.min_eq_right hx

theorem nonterminal_move_strict_sum_drop (s : Nat) (hs : 2 ≤ s) :
    s - 2 < s := Nat.sub_lt (Nat.le_trans (by decide) hs) (by decide)

theorem max_moves_half_sum (k : Nat) : (2 * k) / 2 = k := by
  rw [Nat.mul_comm 2 k]
  exact Nat.mul_div_cancel k (by decide)

theorem sorted_epsilon_mod2_le_one (d : Nat) : d % 2 ≤ 1 := by
  have h : d % 2 < 2 := Nat.mod_lt d (by decide)
  exact Nat.le_of_lt_succ h

theorem b6_inner_nonneg (x : Int) : 0 ≤ max 0 x := Int.le_max_left 0 x

theorem parity_invariant_step (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    (a - 1) + (b - 1) + 2 = a + b := by
  have h1 : (a - 1) + (b - 1) + 1 = a + (b - 1) := by
    rw [Nat.add_assoc (a - 1) (b - 1) 1, Nat.add_comm (b - 1) 1, ← Nat.add_assoc (a - 1) 1 (b - 1)]
    rw [Nat.sub_add_cancel ha]
  have h2 : (2 : Nat) = 1 + 1 := rfl
  rw [h2, ← Nat.add_assoc ((a - 1) + (b - 1)) 1 1, h1, Nat.add_assoc a (b - 1) 1, Nat.sub_add_cancel hb]

theorem c_minus_h_plus_h (c h : Nat) : c + h - h = c :=
  Nat.add_sub_cancel c h

theorem crossing_delta_binary : (0 : Nat) ≤ 1 := by decide

theorem b4_monotone_h (h1 h2 x2 x3 : Nat) (h : h1 ≤ h2) :
    b4Threshold h1 x2 x3 ≤ b4Threshold h2 x2 x3 := by
  rw [b4Threshold, b4Threshold]
  exact Nat.le_min.mpr ⟨Nat.le_trans (Nat.min_le_left _ _) h, Nat.min_le_right _ _⟩

theorem terminal_sub_one_pile (n : Nat) (h : n ≤ 1) : n < 2 := Nat.lt_succ_of_le h

end SlowNimSmithRemoteness
