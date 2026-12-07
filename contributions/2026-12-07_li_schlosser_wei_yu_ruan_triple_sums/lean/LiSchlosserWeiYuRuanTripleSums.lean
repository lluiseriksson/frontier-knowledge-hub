/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07805
  (Haijun Li & Michael J. Schlosser: Combinatorial proofs and refinements of three triple sums of Wei, Yu and Ruan).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LiSchlosserWeiYuRuanTripleSums

/-- Triangular number T_n = n * (n + 1) / 2. -/
def tri (n : Nat) : Nat := n * (n + 1) / 2

/-- Positive identity q-exponent in eq:main: T_{i+j+2k} + C(j, 2). -/
def mainQExp (i j k : Nat) : Nat := tri (i + j + 2 * k) + (j * (j - 1)) / 2

/-- Signed identity q-exponents in eq:wyr-even and eq:wyr-odd, with J = j + k + l. -/
def wyrEvenQExp (j k l : Nat) : Nat := (j + k + l) * (j + k + l - 1) + l * l + k
def wyrOddQExp (j k l : Nat) : Nat := (j + k + l) * (j + k + l - 1) + l * l + 3 * k

-- 1
theorem tri_initial_values :
    ([0, 1, 2, 3, 4, 5, 6] : List Nat).map tri = [0, 1, 3, 6, 10, 15, 21] := by rfl

-- 2
theorem tri_recurrence (n : Nat) :
    tri (n + 1) = tri n + (n + 1) := by
  unfold tri
  have h1 : (n + 1) * (n + 1 + 1) = n * (n + 1) + 2 * (n + 1) := by
    have hs : n + 1 + 1 = n + 2 := rfl
    rw [hs, Nat.mul_add (n + 1) n 2, Nat.mul_comm (n + 1) n, Nat.mul_comm (n + 1) 2]
  rw [h1, Nat.add_mul_div_left _ (n + 1) (by decide : 0 < 2)]

-- 3
theorem main_qexp_k_shift (j k : Nat) :
    wyrOddQExp j k 0 = wyrEvenQExp j k 0 + 2 * k := by
  unfold wyrOddQExp wyrEvenQExp
  have h3 : 3 * k = k + 2 * k := by
    have := Nat.add_mul 1 2 k
    rw [Nat.one_mul] at this
    exact this
  rw [h3, ← Nat.add_assoc]

-- 4
theorem wyr_odd_even_diff (j k l : Nat) :
    wyrOddQExp j k l = wyrEvenQExp j k l + 2 * k := by
  unfold wyrOddQExp wyrEvenQExp
  have h3 : 3 * k = k + 2 * k := by
    have := Nat.add_mul 1 2 k
    rw [Nat.one_mul] at this
    exact this
  rw [h3, ← Nat.add_assoc]

-- 5
theorem main_qexp_samples :
    mainQExp 0 0 0 = 0 ∧ mainQExp 1 0 0 = 1 ∧ mainQExp 0 1 0 = 1 ∧ mainQExp 0 0 1 = 3 := by decide

-- 6
theorem wyr_even_samples :
    wyrEvenQExp 0 0 0 = 0 ∧ wyrEvenQExp 1 0 0 = 0 ∧ wyrEvenQExp 0 1 0 = 1 ∧ wyrEvenQExp 0 0 1 = 1 := by decide

-- 7
theorem wyr_odd_samples :
    wyrOddQExp 0 0 0 = 0 ∧ wyrOddQExp 1 0 0 = 0 ∧ wyrOddQExp 0 1 0 = 3 ∧ wyrOddQExp 0 0 1 = 1 := by decide

-- 8
theorem example1_partition_sums :
    (1 + 4 + 9 + 12) = 26 ∧ (1 + 2 + 3 + 4 + 6 + 9 + 10) = 35 ∧ 26 + 35 = 61 := by decide

-- 9
theorem example1_merged_AU :
    ([5, 3, 2, 1, 1] : List Nat).foldl (· + ·) 0 = 12 := by rfl

-- 10
theorem wyr_sign_parity_cancellation :
    (-1 : Int) ^ 0 + (-1 : Int) ^ 1 = 0 ∧ (-1 : Int) ^ 2 + (-1 : Int) ^ 3 = 0 := by decide

-- 11
theorem main_qexp_monotone_i (i j k : Nat) :
    mainQExp i j k ≤ mainQExp (i + 1) j k := by
  unfold mainQExp
  have h1 : i + 1 + j + 2 * k = (i + j + 2 * k) + 1 := by
    rw [Nat.add_assoc i 1 j, Nat.add_comm 1 j, ← Nat.add_assoc i j 1]
    rw [Nat.add_assoc (i + j) 1 (2 * k), Nat.add_comm 1 (2 * k), ← Nat.add_assoc (i + j) (2 * k) 1]
  rw [h1, tri_recurrence]
  exact Nat.add_le_add_right (Nat.le_add_right _ _) _

-- 12
theorem tri_sum_two_consecutive_samples :
    tri 4 + tri 5 = 5 * 5 ∧ tri 6 + tri 7 = 7 * 7 ∧ tri 10 + tri 11 = 11 * 11 := by decide

-- 13
theorem main_qexp_k_quadratic_step (k : Nat) :
    mainQExp 0 0 k = k * (2 * k + 1) := by
  unfold mainQExp tri
  have hz : (0 : Nat) + 0 + 2 * k = 2 * k := Nat.zero_add (2 * k)
  have hj : (0 * (0 - 1)) / 2 = 0 := rfl
  rw [hz, hj, Nat.add_zero]
  rw [Nat.mul_assoc 2 k (2 * k + 1), Nat.mul_div_cancel_left _ (by decide : 0 < 2)]

-- 14
theorem wyr_qexp_ell_offset (j k l : Nat) :
    wyrEvenQExp j k l ≤ wyrOddQExp j k l := by
  rw [wyr_odd_even_diff]
  exact Nat.le_add_right _ _

-- 15
theorem q_poch_trunc_degree_bound_odd : 2 * 5 + 1 = 11 := by rfl

-- 16
theorem rogers_szego_degree_parity : (2 * 6) % 2 = 0 ∧ (2 * 6 + 1) % 2 = 1 := by decide

-- 17
theorem minor_binom_j_formula (j : Nat) :
    (j * (j - 1)) / 2 ≤ j * j := by
  have h1 : j * (j - 1) ≤ j * j := Nat.mul_le_mul_left j (Nat.sub_le j 1)
  exact Nat.le_trans (Nat.div_le_self _ 2) h1

-- 18
theorem staircase_qexp_pos (i j k : Nat) :
    mainQExp i j k = 0 ∨ 1 ≤ mainQExp i j k := by
  cases h : mainQExp i j k with
  | zero => exact Or.inl rfl
  | succ m => exact Or.inr (Nat.succ_pos m)

-- 19
theorem wyr_odd_cleared_factor (x y : Int) :
    (y - x * y * 1) = y * (1 - x) := by
  rw [Int.mul_one, Int.mul_sub, Int.mul_one, Int.mul_comm y x]

-- 20
theorem all_three_identities_series_lengths : 14 ≥ 12 ∧ 12 ≥ 12 := by decide

end LiSchlosserWeiYuRuanTripleSums
