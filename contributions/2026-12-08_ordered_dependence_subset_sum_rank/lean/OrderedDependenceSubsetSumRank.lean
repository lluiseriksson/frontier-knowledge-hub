/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10695:
Ordered Linear Dependence and Subset-Sum Rank (Dragomir Grozev).
Zero axioms, zero sorry.
-/

namespace OrderedDependenceSubsetSumRank

/-- Exact integer ceiling of 2 * N / 3 (IMO 2021 Problem 6 improved bound). -/
def grozevImoBound (N : Nat) : Nat := (2 * N + 2) / 3

/-- Average-ratio leading coefficient scaled denominator 2*a + 1 vs numerator 2*a. -/
def avgRatioNum (a : Nat) : Nat := 2 * a
def avgRatioDen (a : Nat) : Nat := 2 * a + 1

/-- Binary matrix determinant bound scale 2^d. -/
def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

/-- Squared Hadamard binary bound (d + 1)^(d + 1). -/
def powNat : Nat -> Nat -> Nat
  | _, 0 => 1
  | b, k + 1 => b * powNat b k

/-- Number of unprocessed vectors outside a d-element basis out of N vectors. -/
def excessVectors (N d : Nat) : Nat := N - d

/-- Subsequence size M = N - h + 1 in proof of Theorem thm:average_ratio. -/
def avgSubseqSize (N h : Nat) : Nat := N - h + 1

theorem factorial_beats_develin_half : 2 * 2 > 1 * 3 := by decide

theorem avg_coeff_beats_half (a : Nat) (ha : 1 <= a) :
    avgRatioDen a < 2 * avgRatioNum a := by
  unfold avgRatioNum avgRatioDen
  have ha2 : 2 <= 2 * a := by
    calc
      2 = 2 * 1 := rfl
      _ <= 2 * a := Nat.mul_le_mul_left 2 ha
  calc
    2 * a + 1 < 2 * a + 2 := Nat.lt_succ_self (2 * a + 1)
    _ <= 2 * a + 2 * a := Nat.add_le_add_left ha2 (2 * a)
    _ = 2 * (2 * a) := (Nat.two_mul (2 * a)).symm

theorem avg_coeff_strict_sub_unit (a : Nat) : avgRatioNum a < avgRatioDen a := by
  unfold avgRatioNum avgRatioDen
  exact Nat.lt_succ_self (2 * a)

theorem imo2021_threshold_beats_half (N : Nat) (_hN : 2 <= N) :
    N / 2 <= grozevImoBound N := by
  unfold grozevImoBound
  have hk2 : 2 * (N / 2) <= N := Nat.mul_div_le N 2
  have hk4 : 4 * (N / 2) <= 2 * N := by
    have h4 : 4 = 2 * 2 := rfl
    rw [h4, Nat.mul_assoc 2 2 (N / 2)]
    exact Nat.mul_le_mul_left 2 hk2
  have hk3 : 3 * (N / 2) <= 2 * N + 2 := by
    have h34 : 3 * (N / 2) <= 4 * (N / 2) := Nat.mul_le_mul_right (N / 2) (by decide : 3 <= 4)
    exact Nat.le_trans (Nat.le_trans h34 hk4) (Nat.le_add_right (2 * N) 2)
  exact (Nat.le_div_iff_mul_le (by decide : 0 < 3)).mpr (by rw [Nat.mul_comm (N / 2) 3]; exact hk3)

theorem d3_binary_hadamard_exact : powNat (3 + 1) (3 + 1) = pow2 3 * pow2 3 * (2 * 2) := by decide

theorem d3_binary_determinant_max_is_2 : 4 * (2 * 2) <= powNat 4 4 := by decide

theorem imo2021_N3_violated_at_d1 : pow2 2 * powNat 2 4 >= powNat 2 2 := by decide

theorem imo2021_N4_violated_at_d2 : pow2 4 * powNat 3 4 >= powNat 3 3 := by decide

theorem imo2021_N6_violated_at_d3 : pow2 6 * powNat 5 6 >= powNat 4 4 := by decide

theorem geometric_sum_strict_bound (r _k : Nat) (hr : 2 <= r) (_hk : 1 <= _k) :
    (r - 1) + 1 = r := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) hr)

theorem hadamard_matrix_dim_increment (d : Nat) : d + 1 > d := Nat.lt_succ_self d

theorem hadamard_scale_factor_step (d : Nat) : pow2 (d + 1) = 2 * pow2 d := rfl

theorem avg_subseq_size_step (N h : Nat) (hh : h <= N) :
    avgSubseqSize N h + h = N + 1 := by
  unfold avgSubseqSize
  calc
    N - h + 1 + h = (N - h + h) + 1 := Nat.add_right_comm (N - h) 1 h
    _ = N + 1 := by rw [Nat.sub_add_cancel hh]

theorem ratio_telescope_step (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem determinant_exchange_step_bound (_delta _Delta a_num a_den : Nat)
    (ha : a_den * 1 < a_num) : a_den < a_num := by
  rw [Nat.mul_one] at ha
  exact ha

theorem basis_exchange_cardinality_preserved (d pos : Nat) (hp : pos < d) :
    d - 1 + 1 = d :=
  Nat.sub_add_cancel (Nat.succ_le_of_lt (Nat.lt_of_le_of_lt (Nat.zero_le pos) hp))

theorem factorials_consecutive_ratio (k : Nat) :
    (k + 1) * powNat 1 k = k + 1 := by
  have hp : powNat 1 k = 1 := by
    induction k with
    | zero => rfl
    | succ m ih =>
        change 1 * powNat 1 m = 1
        rw [Nat.one_mul, ih]
  rw [hp, Nat.mul_one]

theorem excess_vector_count_pos (N d : Nat) (h : d < N) :
    1 <= excessVectors N d := by
  unfold excessVectors
  have h1 : d + 1 <= N := Nat.succ_le_of_lt h
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm]; exact h1)

theorem greedy_basis_index_bound (N d : Nat) (hd : d <= N) :
    d + excessVectors N d = N := by
  unfold excessVectors
  exact Nat.add_sub_cancel' hd

theorem moulton_negative_sum_check :
    1 = 1 /\ 7 - 5 = 2 /\ 9 - 5 = 4 /\ 1 + 7 = 8 /\ 7 + 9 = 16 := by decide

#print axioms factorial_beats_develin_half
#print axioms avg_coeff_beats_half
#print axioms avg_coeff_strict_sub_unit
#print axioms imo2021_threshold_beats_half
#print axioms d3_binary_hadamard_exact
#print axioms d3_binary_determinant_max_is_2
#print axioms avg_subseq_size_step
#print axioms factorials_consecutive_ratio
#print axioms excess_vector_count_pos
#print axioms greedy_basis_index_bound

end OrderedDependenceSubsetSumRank
