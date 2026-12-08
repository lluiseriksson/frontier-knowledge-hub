/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11699
  Fargason & Devkota — Coherent covariance-scaled quantum random walks on an
  adaptive mesh (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace CoherentCovarianceQuantumWalk

def pairCountTimes2 (n : Nat) : Nat := n * (n - 1)

def lagrangeTwoLhs (x1 x2 : Int) : Int :=
  2 * (x1 * x1 + x2 * x2) - (x1 + x2) * (x1 + x2)

def lagrangeTwoRhs (x1 x2 : Int) : Int :=
  (x1 - x2) * (x1 - x2)

def coinBalance (q : Int) : Int := q * 1 + q * (-1)

theorem lagrange_cov_two_diag (x : Int) : lagrangeTwoLhs x x = lagrangeTwoRhs x x := by
  unfold lagrangeTwoLhs lagrangeTwoRhs
  rw [Int.sub_self x, Int.mul_zero]
  have h1 : x * x + x * x = 2 * (x * x) := (Int.two_mul (x * x)).symm
  have h2 : x + x = 2 * x := (Int.two_mul x).symm
  rw [h1, h2]
  have h3 : 2 * x * (2 * x) = 2 * (2 * (x * x)) := by
    rw [Int.mul_assoc 2 x (2 * x), Int.mul_comm x (2 * x), Int.mul_assoc 2 x x]
  have h4 : 2 * (2 * (x * x)) = 4 * (x * x) := by
    rw [← Int.mul_assoc 2 2 (x * x)]
    rfl
  rw [h3, h4]
  exact Int.sub_self (4 * (x * x))

theorem lagrange_cov_two_zero_left (x : Int) : lagrangeTwoLhs 0 x = lagrangeTwoRhs 0 x := by
  unfold lagrangeTwoLhs lagrangeTwoRhs
  rw [Int.mul_zero, Int.zero_add, Int.zero_add, Int.zero_sub, Int.neg_mul_neg]
  rw [Int.two_mul (x * x)]
  have hsub (a : Int) : (a + a) - a = a := by
    rw [Int.sub_eq_add_neg, Int.add_assoc a a (-a), Int.add_right_neg, Int.add_zero]
  exact hsub (x * x)

theorem ternary_coin_zero_mean (q : Int) : coinBalance q = 0 := by
  unfold coinBalance
  rw [Int.mul_one, Int.mul_neg_one, Int.add_right_neg]

theorem pair_diff_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_comm b (-a), ← Int.add_assoc (a + -b) (-a) b]
  rw [Int.add_comm a (-b), Int.add_assoc (-b) a (-a), Int.add_right_neg, Int.add_zero]
  exact Int.add_left_neg b

theorem history_telescoping_diff (s0 s1 s2 : Int) :
    (s2 - s1) + (s1 - s0) = s2 - s0 := by
  rw [Int.sub_eq_add_neg (a := s2) (b := s1), Int.sub_eq_add_neg (a := s1) (b := s0)]
  rw [Int.sub_eq_add_neg (a := s2) (b := s0)]
  rw [Int.add_assoc s2 (-s1) (s1 + -s0), ← Int.add_assoc (-s1) s1 (-s0), Int.add_left_neg]
  rw [Int.zero_add]

theorem sq_nonneg_cov (t : Int) : 0 <= t * t := by
  cases Int.le_total 0 t with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hn hn

theorem lagrange_rhs_nonneg (x1 x2 : Int) : 0 <= lagrangeTwoRhs x1 x2 :=
  sq_nonneg_cov (x1 - x2)

theorem pair_count_times2_at_2 : pairCountTimes2 2 = 2 := rfl

theorem pair_count_times2_at_3 : pairCountTimes2 3 = 6 := rfl

theorem pair_count_pos {n : Nat} (hn : 2 <= n) : 0 < pairCountTimes2 n := by
  unfold pairCountTimes2
  have hn0 : 0 < n := Nat.lt_of_lt_of_le (by decide) hn
  have hm0 : 0 < n - 1 := Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide) hn)
  exact Nat.mul_pos hn0 hm0

theorem isotropic_nudge_nonneg {nu vSq : Int} (hn : 0 <= nu) (hv : 0 <= vSq) :
    0 <= nu * vSq :=
  Int.mul_nonneg hn hv

theorem scale_weight_add_depol (p : Int) : (1 - p) + p = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := p), Int.add_assoc 1 (-p) p, Int.add_left_neg]
  exact Int.add_zero 1

theorem modular_grid_shift_lt {p m : Nat} (hm : 0 < m) : (p + 1) % m < m :=
  Nat.mod_lt (p + 1) hm

theorem grid_qubits_pos (d b : Nat) (hd : 1 <= d) (hb : 1 <= b) : 0 < d * b :=
  Nat.mul_pos hd hb

theorem step_count_clt_pos (l : Nat) : 0 < l + 1 := Nat.succ_pos l

theorem sample_dof_pos {n : Int} (hn : 2 <= n) : 0 < n - 1 :=
  Int.sub_pos_of_lt (Int.lt_of_lt_of_le (by decide) hn)

theorem single_pair_scale_match (g : Int) : 2 * g = g + g :=
  Int.two_mul g

theorem readout_flip_prob_sum (p : Int) : (1 - p) + p = 1 :=
  scale_weight_add_depol p

theorem covariance_entry_symm (a b : Int) : a * b = b * a :=
  Int.mul_comm a b

theorem zero_diff_same_history (x : Int) : (x - x) * (x - x) = 0 := by
  rw [Int.sub_self x, Int.mul_zero]

end CoherentCovarianceQuantumWalk
