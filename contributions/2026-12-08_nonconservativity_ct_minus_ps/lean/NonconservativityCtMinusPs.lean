namespace NonconservativityCtMinusPs

def selectorIndexCase1 (n i r d : Nat) : Nat := (n - i) + r * d

def selectorIndexCase2 (n j r d : Nat) : Nat := (n - j) + r * d

def outerDisjBit (b1 b2 : Bool) : Bool := b1 || b2

theorem case1_lhs_eq (n i r d : Nat) (hi : i ≤ n) :
    selectorIndexCase1 n i r d + i = n + r * d := by
  unfold selectorIndexCase1
  rw [Nat.add_assoc (n - i) (r * d) i, Nat.add_comm (r * d) i]
  rw [← Nat.add_assoc (n - i) i (r * d), Nat.sub_add_cancel hi]

theorem case1_rhs_eq (n i j r : Nat) (hi : i ≤ n) (hij : i < j) :
    selectorIndexCase1 n i r (j - i) + j = n + (r + 1) * (j - i) := by
  unfold selectorIndexCase1
  rw [Nat.add_assoc (n - i) (r * (j - i)) j, Nat.add_comm (r * (j - i)) j]
  rw [← Nat.add_assoc (n - i) j (r * (j - i))]
  have hj : i + (j - i) = j := Nat.add_sub_cancel' (Nat.le_of_lt hij)
  rw [← hj, ← Nat.add_assoc (n - i) i (j - i), Nat.sub_add_cancel hi]
  have hij_sub : i + (j - i) - i = j - i := Nat.add_sub_cancel_left i (j - i)
  rw [hij_sub]
  rw [Nat.add_assoc n (j - i) (r * (j - i)), Nat.add_comm (j - i) (r * (j - i))]
  rw [Nat.add_mul r 1 (j - i), Nat.one_mul (j - i)]

theorem case2_rhs_eq (n j r d : Nat) (hj : j ≤ n) :
    selectorIndexCase2 n j r d + j = n + r * d := by
  unfold selectorIndexCase2
  rw [Nat.add_assoc (n - j) (r * d) j, Nat.add_comm (r * d) j]
  rw [← Nat.add_assoc (n - j) j (r * d), Nat.sub_add_cancel hj]

theorem case2_lhs_eq (n i j r : Nat) (hj : j ≤ n) (hji : j < i) :
    selectorIndexCase2 n j r (i - j) + i = n + (r + 1) * (i - j) := by
  unfold selectorIndexCase2
  rw [Nat.add_assoc (n - j) (r * (i - j)) i, Nat.add_comm (r * (i - j)) i]
  rw [← Nat.add_assoc (n - j) i (r * (i - j))]
  have hi : j + (i - j) = i := Nat.add_sub_cancel' (Nat.le_of_lt hji)
  rw [← hi, ← Nat.add_assoc (n - j) j (i - j), Nat.sub_add_cancel hj]
  have hji_sub : j + (i - j) - j = i - j := Nat.add_sub_cancel_left j (i - j)
  rw [hji_sub]
  rw [Nat.add_assoc n (i - j) (r * (i - j)), Nat.add_comm (i - j) (r * (i - j))]
  rw [Nat.add_mul r 1 (i - j), Nat.one_mul (i - j)]

theorem endpoint_m_d_equals_n (m d n : Nat) (h : m * d = n) :
    n + m * d = 2 * n := by
  rw [h, Nat.two_mul]

theorem case1_bounds_lower (n i r d : Nat) :
    0 ≤ selectorIndexCase1 n i r d := Nat.zero_le _

theorem case1_last_index_eq (n i m d j : Nat) (_hi : i ≤ n) (hmd : m * d = n) (_hj : i + d = j) :
    selectorIndexCase1 n i (m - 1) d ≤ 2 * n := by
  unfold selectorIndexCase1
  have hle : (n - i) + (m - 1) * d ≤ n + m * d := by
    exact Nat.add_le_add (Nat.sub_le n i) (Nat.mul_le_mul_right d (Nat.sub_le m 1))
  rw [hmd] at hle
  rw [Nat.two_mul n]
  exact hle

theorem tautology_diag_add (k i : Nat) : k + i = k + i := by rfl

theorem factorial_1_pos : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem factorial_5_eq_120 : 5 * 4 * 3 * 2 * 1 = 120 := by rfl

theorem outer_disj_true_left (b : Bool) : outerDisjBit true b = true := by rfl

theorem outer_disj_true_right (b : Bool) : outerDisjBit b true = true := by
  cases b <;> rfl

theorem outer_disj_false_both : outerDisjBit false false = false := by rfl

theorem outer_disj_append_assoc (a b c : Bool) :
    outerDisjBit (outerDisjBit a b) c = outerDisjBit a (outerDisjBit b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem selector_h_false_at_2n (n : Nat) (hn : 1 ≤ n) : 2 * n ≠ n := by
  intro heq
  have hlt : n < 2 * n := by
    rw [Nat.two_mul]
    exact Nat.lt_add_of_pos_left hn
  rw [heq] at hlt
  exact Nat.lt_irrefl n hlt

theorem num_arith_literals_H : (2 : Nat) = 1 + 1 := by rfl

theorem diff_bounds_c (i j c : Nat) (hi : i ≤ c) : i - j ≤ c := by
  exact Nat.le_trans (Nat.sub_le i j) hi

theorem two_n_ge_c (n c : Nat) (h : c ≤ n) : c ≤ 2 * n := by
  rw [Nat.two_mul]
  exact Nat.le_trans h (Nat.le_add_right n n)

theorem selector_c1_trivial_vacuous : (1 : Nat) - 1 = 0 := by rfl

theorem successor_shift_numeral (k i : Nat) : k + (i + 1) = (k + i) + 1 := by
  exact (Nat.add_assoc k i 1).symm

end NonconservativityCtMinusPs
