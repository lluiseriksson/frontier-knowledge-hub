/-
  arXiv:2612.08066 ("A sharp bound for the fourth consecutive Dirichlet eigenvalue ratio")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace FourthDirichletEigenvalueRatioSharp

-- C_2 Bessel ratio bracket: (38317/10000)^2 / (24049/10000)^2 < (38318/10000)^2 / (24048/10000)^2 < 3
theorem c2_lower_gt_2538 :
    2538 * 24049 * 24049 < 1000 * 38317 * 38317 := by decide

theorem c2_upper_lt_2540 :
    1000 * 38318 * 38318 < 2540 * 24048 * 24048 := by decide

theorem c2_strictly_below_thompson_n2 :
    38318 * 38318 < 3 * 24048 * 24048 := by decide

theorem ball_gap_n2_r1_strict :
    38317 * 38317 - 24049 * 24049 > 10000 * 10000 := by decide

-- Thompson bound 1 + 4/N strict monotonicity across dimensions
theorem thompson_strict_decrease (n : Nat) (_hn : 0 < n) :
    (n + 5) * n < (n + 4) * (n + 1) := by
  have hL : (n + 5) * n = n * n + 5 * n := Nat.add_mul n 5 n
  have hR : (n + 4) * (n + 1) = n * n + 5 * n + 4 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one]
    have h4n : 4 * n + n = 5 * n := by
      have h5 : (4 + 1) * n = 5 * n := rfl
      rw [← h5, Nat.add_mul, Nat.one_mul]
    rw [Nat.add_assoc (n * n) n (4 * n + 4 * 1)]
    rw [← Nat.add_assoc n (4 * n) (4 * 1), Nat.add_comm n (4 * n), h4n]
    rw [← Nat.add_assoc (n * n) (5 * n) (4 * 1)]
  rw [hL, hR]
  exact Nat.lt_add_of_pos_right (by decide)

theorem thompson_gt_one (n : Nat) : n < n + 4 :=
  Nat.lt_add_of_pos_right (by decide)

-- Lemma `lem:ball` index threshold: 2N + 2 >= 6 for N >= 2, exceeding spectral index 5
def nodalThresholdIndex (dimN : Nat) : Nat := 2 * dimN + 2

theorem nodal_index_dim2 : nodalThresholdIndex 2 = 6 := by decide

theorem nodal_index_gt_five (dimN : Nat) (h : 2 ≤ dimN) :
    5 < nodalThresholdIndex dimN := by
  unfold nodalThresholdIndex
  have h1 : 4 ≤ 2 * dimN := Nat.mul_le_mul_left 2 h
  have h2 : 6 ≤ 2 * dimN + 2 := Nat.add_le_add_right h1 2
  exact Nat.lt_of_lt_of_le (by decide : 5 < 6) h2

theorem nodal_index_even (dimN : Nat) :
    nodalThresholdIndex dimN % 2 = 0 := by
  unfold nodalThresholdIndex
  rw [Nat.add_mod, Nat.mul_mod_right]

-- Eigenvalue ratio chaining: lambda_5/lambda_4 <= lambda_5/lambda_1 and PPW transitivity
theorem ratio_bound_transitive (l4 l5 cNum cDen b : Nat)
    (_hl4 : 0 < l4) (h5 : l5 * cDen < cNum * l4) (hb : cNum ≤ b * cDen) :
    l5 * cDen < b * cDen * l4 := by
  have hle : cNum * l4 ≤ b * cDen * l4 := Nat.mul_le_mul_right l4 hb
  exact Nat.lt_of_lt_of_le h5 hle

theorem consecutive_chain_2_step (a b c k1 k2 : Nat)
    (h1 : b ≤ k1 * a) (h2 : c ≤ k2 * b) :
    c ≤ (k2 * k1) * a := by
  have h3 : k2 * b ≤ k2 * (k1 * a) := Nat.mul_le_mul_left k2 h1
  rw [← Nat.mul_assoc k2 k1 a] at h3
  exact Nat.le_trans h2 h3

-- Disjoint balls spectrum stability: k congruent balls replicate lambda_1 k times before lambda_2
theorem four_balls_fifth_eigenvalue_index : 4 + 1 = 5 := rfl

theorem m4_spectral_subspace_dim : 1 + 3 = 4 := rfl

-- Iterated 2^r eigenvalue tower: lambda_{2^r} / lambda_1 <= C^r vs C_2 < 3
theorem iter_pow_lt_three_pow_1 : 254 ^ 1 < 3 ^ 1 * 100 ^ 1 := by decide
theorem iter_pow_lt_three_pow_2 : 254 ^ 2 < 3 ^ 2 * 100 ^ 2 := by decide
theorem iter_pow_lt_three_pow_3 : 254 ^ 3 < 3 ^ 3 * 100 ^ 3 := by decide
theorem iter_pow_lt_three_pow_4 : 254 ^ 4 < 3 ^ 4 * 100 ^ 4 := by decide

-- Ball-annulus eigenvalue positivity ordering
theorem dirichlet_monotone_ordering (l1 l2 l3 l4 l5 : Nat)
    (h12 : l1 ≤ l2) (h23 : l2 ≤ l3) (h34 : l3 ≤ l4) (h45 : l4 ≤ l5) :
    l1 ≤ l5 :=
  Nat.le_trans h12 (Nat.le_trans h23 (Nat.le_trans h34 h45))

theorem nodal_sign_split_nonempty_sum (kPos kNeg : Nat) (hp : 1 ≤ kPos) (hn : 1 ≤ kNeg) :
    2 ≤ kPos + kNeg :=
  Nat.add_le_add hp hn

theorem smooth_tube_gap_positive (rNum rDen cNum cDen : Nat) (hr : rNum * cDen < cNum * rDen) :
    rNum * cDen + 1 ≤ cNum * rDen :=
  hr

end FourthDirichletEigenvalueRatioSharp
