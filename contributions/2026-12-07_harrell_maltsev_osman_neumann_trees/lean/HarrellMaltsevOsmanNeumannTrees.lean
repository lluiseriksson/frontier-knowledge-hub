/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07681
  (Harrell, Maltsev, Osman: Maximisers for the ratio of the first two non-trivial eigenvalues of the Neumann Laplacian on metric trees).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace HarrellMaltsevOsmanNeumannTrees

/-- Balanced double star leaf partition a = floor((M-1)/2), b = ceil((M-1)/2) for M >= 5. -/
def bdsLeft (m : Nat) : Nat := (m - 1) / 2
def bdsRight (m : Nat) : Nat := m / 2

/-- Cleared-denominator Kirchhoff secular polynomial:
    ((2a+1) n - D)((2b+1) n - D) - (n + D)^2
    evaluated at n = M + 1, D = 2*a*b + M - 1! -/
def kirchSecularEval (a b n d : Int) : Int :=
  ((2 * a + 1) * n - d) * ((2 * b + 1) * n - d) - (n + d) * (n + d)

def meanTimes3 (x y z : Int) : Int := x + y + z

-- 1
theorem bds_leaf_partition_sum_m5_to_12 :
    ([5, 6, 7, 8, 9, 10, 11, 12] : List Nat).map (fun m => bdsLeft m + bdsRight m) =
    [4, 5, 6, 7, 8, 9, 10, 11] := by rfl

-- 2
theorem bds_both_sides_at_least_two_m5 :
    2 ≤ bdsLeft 5 ∧ 2 ≤ bdsRight 5 := ⟨by decide, by decide⟩

-- 3
theorem bds_both_sides_at_least_two_m6 :
    2 ≤ bdsLeft 6 ∧ 2 ≤ bdsRight 6 := ⟨by decide, by decide⟩

-- 4
theorem kirch_secular_zero_m5 :
    kirchSecularEval 2 2 6 12 = 0 := by rfl

-- 5
theorem kirch_secular_zero_m6 :
    kirchSecularEval 2 3 7 17 = 0 := by rfl

-- 6
theorem kirch_secular_zero_m7 :
    kirchSecularEval 3 3 8 24 = 0 := by rfl

-- 7
theorem kirch_secular_zero_m8 :
    kirchSecularEval 3 4 9 31 = 0 := by rfl

-- 8
theorem kirch_secular_zero_m9 :
    kirchSecularEval 4 4 10 40 = 0 := by rfl

-- 9
theorem kirch_secular_zero_m10 :
    kirchSecularEval 4 5 11 49 = 0 := by rfl

-- 10
theorem kirch_secular_odd_general (k : Int) :
    -- M = 2k + 1 => a = b = k, n = 2k + 2, D = 2k^2 + 2k -> D = k * n!
    -- Wait: ((2k+1) - k)^2 * n^2 - ((1 + k) * n)^2 = (k + 1)^2 n^2 - (k + 1)^2 n^2 = 0!!
    kirchSecularEval k k (2 * k + 2) (k * (2 * k + 2)) = 0 := by
  dsimp only [kirchSecularEval]
  have h1 : (2 * k + 1) * (2 * k + 2) - k * (2 * k + 2) = (k + 1) * (2 * k + 2) := by
    rw [← Int.sub_mul (2 * k + 1) k (2 * k + 2),
        Int.sub_eq_add_neg, Int.add_assoc (2 * k) 1 (-k), Int.add_comm 1 (-k),
        ← Int.add_assoc (2 * k) (-k) 1, ← Int.sub_eq_add_neg,
        Int.two_mul k, Int.add_sub_cancel]
  have h2 : (2 * k + 2) + k * (2 * k + 2) = (k + 1) * (2 * k + 2) := by
    rw [Int.add_comm (2 * k + 2) (k * (2 * k + 2)), Int.add_mul k 1 (2 * k + 2), Int.one_mul]
  rw [h1, h2, Int.sub_self]

-- 11
theorem kirch_secular_root_table_odd_m :
    ([5, 7, 9, 11, 13] : List Nat).map (fun m => (m + 1) * ((m - 1) / 2) == 2 * bdsLeft m * bdsRight m + m - 1) =
    [true, true, true, true, true] := by rfl

-- 12
theorem kirch_secular_even_seq_witnesses :
    ([6, 8, 10, 12, 14] : List Nat).map (fun m => kirchSecularEval (bdsLeft m) (bdsRight m) (m + 1) (2 * bdsLeft m * bdsRight m + m - 1)) =
    [0, 0, 0, 0, 0] := by rfl

-- 13
theorem kirch_secular_odd_seq_witnesses :
    ([5, 7, 9, 11, 13] : List Nat).map (fun m => kirchSecularEval (bdsLeft m) (bdsRight m) (m + 1) (2 * bdsLeft m * bdsRight m + m - 1)) =
    [0, 0, 0, 0, 0] := by rfl

-- 14
theorem jensen_variance_nonneg_sq (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat m => exact Int.natCast_nonneg (m * m)
  | negSucc m => exact Int.natCast_nonneg ((m + 1) * (m + 1))

-- 15
theorem jensen_cube_strict_sample_123 :
    (1 + 8 + 27 : Nat) * 9 > (1 + 2 + 3) ^ 3 := by decide

-- 16
theorem jensen_cube_strict_sample_135 :
    (1 + 27 + 125 : Nat) * 9 > (1 + 3 + 5) ^ 3 := by decide

-- 17
theorem bds_min_total_edges_5 :
    2 + 2 + 1 = 5 := by rfl

-- 18
theorem bds_even_denom_formula_k2 :
    2 * 2 * 2 + 4 * 2 + 1 = 17 := by rfl

-- 19
theorem kirch_secular_symm_ab (a b n d : Int) :
    kirchSecularEval a b n d = kirchSecularEval b a n d := by
  dsimp only [kirchSecularEval]
  rw [Int.mul_comm ((2 * a + 1) * n - d) ((2 * b + 1) * n - d)]

-- 20
theorem bds_leaf_partition_bounds (m : Nat) (hm : 5 ≤ m) :
    2 ≤ (m - 1) / 2 := by
  -- Use monotonicity Nat.div_le_div_right from 4 ≤ m - 1!
  have h4 : 4 ≤ m - 1 := by
    exact Nat.le_sub_of_add_le hm
  exact Nat.le_trans (by decide : 2 ≤ 4 / 2) (Nat.div_le_div_right h4)

end HarrellMaltsevOsmanNeumannTrees
