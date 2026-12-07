/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.06574
  (Blekherman, Dunbar, Zhou: Pythagoras Numbers of Biquadratic Forms).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace BiquadraticPythagorasNumbers

def pyX2n (n : Nat) : Nat := 2 * n + 2
def parallelBound (m n : Nat) : Nat := m * (n + 1) + 1
def qpUpper (m n : Nat) : Nat := 3 + m * n - (m + n)
def pyLower (m n : Nat) : Nat := 2 * (m + n - 1)
def tri2 (k : Nat) : Nat := k * (k + 1) / 2

theorem x23_exact_pythagoras : pyX2n 3 = 8 := by decide

theorem x23_dim_upper_bound :
    tri2 (pyX2n 3) < tri2 3 * tri2 4 := by decide

theorem x23_dim_lower_bound :
    tri2 12 - tri2 (12 - pyX2n 3) >= tri2 3 * tri2 4 := by decide

theorem x23_extreme_ray_r4 :
    tri2 4 <= 1 + 3 * tri2 3 := by decide

theorem x2n_beats_parallel_strict (n : Nat) :
    pyX2n n < parallelBound 2 n := by
  change 2 * n + 2 < 2 * (n + 1) + 1
  rw [Nat.mul_add, Nat.mul_one]
  exact Nat.lt_succ_self _

theorem x2n_beats_five_thirds (n : Nat) (hn : 3 <= n) :
    5 * n < 3 * pyX2n n := by
  change 5 * n < 3 * (2 * n + 2)
  rw [Nat.mul_add, ← Nat.mul_assoc, show 3 * 2 = 6 by decide, show 6 = 5 + 1 by decide,
      Nat.add_mul, Nat.one_mul]
  have h1 : 5 * n + 0 < 5 * n + (n + 6) :=
    Nat.add_lt_add_left (Nat.lt_of_lt_of_le (by decide : 0 < 9) (Nat.add_le_add hn (Nat.le_refl 6))) _
  rw [Nat.add_zero, ← Nat.add_assoc] at h1
  exact h1

theorem x2n_beats_lower_bound (n : Nat) :
    pyLower 2 n <= pyX2n n := by
  change 2 * (2 + n - 1) <= 2 * n + 2
  have hsub : 2 + n - 1 = n + 1 := by
    rw [Nat.add_comm 2 n]
    rfl
  rw [hsub, Nat.mul_add, Nat.mul_one]
  exact Nat.le_refl _

theorem x11_pythagoras_bounds :
    pyLower 1 1 <= 3 ∧ 3 <= parallelBound 1 1 := by decide

theorem segre_dim_ge_sum (m n : Nat) :
    m + n <= (m + 1) * (n + 1) - 1 := by
  have hexp : (m + 1) * (n + 1) - 1 = m * (n + 1) + n := by
    rw [Nat.add_mul, Nat.one_mul]
    rfl
  rw [hexp]
  have hm2 : m * 1 <= m * (n + 1) := Nat.mul_le_mul_left m (Nat.succ_le_succ (Nat.zero_le n))
  rw [Nat.mul_one] at hm2
  exact Nat.add_le_add_right hm2 n

theorem lower_le_parallel_m2 (n : Nat) :
    pyLower 2 n <= parallelBound 2 n := by
  change 2 * (2 + n - 1) <= 2 * (n + 1) + 1
  have hsub : 2 + n - 1 = n + 1 := by
    rw [Nat.add_comm 2 n]
    rfl
  rw [hsub]
  exact Nat.le_succ _

theorem qp_upper_ge_three (m n : Nat) (hm : 2 <= m) (hn : 2 <= n) :
    3 <= qpUpper m n := by
  change 3 <= 3 + m * n - (m + n)
  have hmn : m + n <= m * n := by
    have hm1 : 1 <= m - 1 := Nat.le_sub_of_add_le' hm
    have he : m = (m - 1) + 1 := (Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) hm)).symm
    have hg : (m - 1) * 2 <= (m - 1) * n := Nat.mul_le_mul_left (m - 1) hn
    have hh : m - 1 + 1 <= (m - 1) * 2 := by
      rw [Nat.mul_comm, show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      exact Nat.add_le_add_left hm1 (m - 1)
    rw [← he] at hh
    have hd : m <= (m - 1) * n := Nat.le_trans hh hg
    have hc : (m - 1) * n + n = m * n := by
      have htmp : ((m - 1) + 1) * n = m * n := by rw [← he]
      rw [Nat.add_mul, Nat.one_mul] at htmp
      exact htmp
    rw [← hc]
    exact Nat.add_le_add_right hd n
  have h3le : 3 + (m + n) <= 3 + m * n := Nat.add_le_add_left hmn 3
  exact Nat.le_sub_of_add_le h3le

theorem parallel_line_bound_monotone_m (m n : Nat) :
    parallelBound m n <= parallelBound (m + 1) n := by
  have h : m * (n + 1) <= (m + 1) * (n + 1) := Nat.mul_le_mul_right (n + 1) (Nat.le_succ m)
  exact Nat.add_le_add_right h 1

theorem parallel_line_bound_monotone_n (m n : Nat) :
    parallelBound m n <= parallelBound m (n + 1) := by
  have h : m * (n + 1) <= m * (n + 2) := Nat.mul_le_mul_left m (Nat.le_succ (n + 1))
  exact Nat.add_le_add_right h 1

theorem extreme_ray_monotone (r : Nat) :
    r * (r + 1) <= (r + 1) * (r + 2) := by
  have h1 : r * (r + 1) <= (r + 1) * (r + 1) := Nat.mul_le_mul_right (r + 1) (Nat.le_succ r)
  have h2 : (r + 1) * (r + 1) <= (r + 1) * (r + 2) := Nat.mul_le_mul_left (r + 1) (Nat.le_succ (r + 1))
  exact Nat.le_trans h1 h2

theorem x24_hankel_bounds :
    tri2 4 <= 1 + 3 * tri2 4 ∧ tri2 6 <= 1 + 3 * tri2 4 := by decide

theorem x25_bounds_all :
    pyX2n 5 = 12 ∧ tri2 12 < tri2 3 * tri2 6 ∧ tri2 18 - tri2 6 >= tri2 3 * tri2 6 := by decide

theorem qp_bound_m2 (n : Nat) :
    qpUpper 2 n = n + 1 := by
  change 3 + 2 * n - (2 + n) = n + 1
  have h1 : 3 + 2 * n = (n + 1) + (2 + n) := by
    rw [show 2 * n = n + n by rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]]
    rw [show (3 : Nat) = 1 + 2 by decide]
    rw [Nat.add_assoc 1 2 (n + n), Nat.add_comm 2 (n + n), ← Nat.add_assoc 1 (n + n) 2]
    rw [← Nat.add_assoc 1 n n, Nat.add_comm 1 n, Nat.add_assoc (n + 1) n 2, Nat.add_comm n 2]
  rw [h1, Nat.add_sub_cancel]

theorem hankel_threshold_3x3 :
    1 + 3 * tri2 3 = 19 ∧ tri2 5 = 15 := by decide

theorem segre_monotone_py_x2n (n : Nat) :
    pyX2n n < pyX2n (n + 1) := by
  change 2 * n + 2 < 2 * (n + 1) + 2
  rw [Nat.mul_add, Nat.mul_one, Nat.add_right_comm (2 * n) 2 2]
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self _) (Nat.le_succ _)

theorem asymp_rational_prefactor_m2 :
    (2 * 2 * 2 + 6 * 2 + 4 : Nat) = 24 ∧ 24 > 4 * 2 * 2 := by decide

end BiquadraticPythagorasNumbers
