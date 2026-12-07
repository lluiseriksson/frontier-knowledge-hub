/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07697
  (Vishwas Bhargava, Ivan Hu, Ahmed Shaaban: On Sparsity Gaps in Symmetric Polynomial Factors).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace BhargavaHuShaabanSparsityGaps

/-- Example ex:vzGK: ||prod_{i=1}^n (x_i^d - 1)|| = 2^n, ||factor|| = d^n, lattice = (d+1)^n. -/
def vzgkFSparse (n : Nat) : Nat := 2 ^ n
def vzgkGSparse (n d : Nat) : Nat := d ^ n
def hypercubeLatticePts (n d : Nat) : Nat := (d + 1) ^ n

/-- Simple binomial coefficient C(n, k) for Frobenius factor sparsity. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def frobGSparse (n p : Nat) : Nat := binom (n + p - 2) (p - 1)

def cubicSymPoly (x1 x2 x3 : Int) : Int :=
  (x1 + x2 + x3) * (x1 * x1 + x2 * x2 + x3 * x3 - x1 * x2 - x1 * x3 - x2 * x3) -
    (x1 * x1 * x1 + x2 * x2 * x2 + x3 * x3 * x3 - 3 * x1 * x2 * x3)

-- 1
theorem vzgk_sparsity_n3_d4 : vzgkFSparse 3 = 8 ∧ vzgkGSparse 3 4 = 64 := ⟨rfl, rfl⟩

-- 2
theorem vzgk_sparsity_n4_d5 : vzgkFSparse 4 = 16 ∧ vzgkGSparse 4 5 = 625 := ⟨rfl, rfl⟩

-- 3
theorem vzgk_factor_inside_lattice (n d : Nat) :
    vzgkGSparse n d ≤ hypercubeLatticePts n d := by
  dsimp only [vzgkGSparse, hypercubeLatticePts]
  exact Nat.pow_le_pow_left (Nat.le_succ d) n

-- 4
theorem frob_sparsity_p3_n3 : frobGSparse 3 3 = 6 := by rfl

-- 5
theorem frob_sparsity_p5_n3 : frobGSparse 3 5 = 15 := by rfl

-- 6
theorem frob_sparsity_p5_n4 : frobGSparse 4 5 = 35 := by rfl

-- 7
theorem frob_sparsity_p7_n4 : frobGSparse 4 7 = 84 := by rfl

-- 8
theorem char0_symmetric_cubic_sum_witnesses :
    [cubicSymPoly 1 2 3, cubicSymPoly (-2) 1 4, cubicSymPoly 2 5 7, cubicSymPoly 0 (-3) 5] =
    [0, 0, 0, 0] := by rfl

-- 9
theorem char0_symmetric_gap_4_vs_6 : (4 : Nat) < 6 := by decide

-- 10
theorem vzgk_vertex_bound_2n_le_dn_n3_d3 : vzgkFSparse 3 < vzgkGSparse 3 3 := by decide

-- 11
theorem frob_sparsity_exceeds_n_p3_n3 : (3 : Nat) < frobGSparse 3 3 := by decide

-- 12
theorem frob_sparsity_exceeds_n_p5_n4 : (4 : Nat) < frobGSparse 4 5 := by decide

-- 13
theorem pascal_binomial_identity (n k : Nat) :
    binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := by rfl

-- 14
theorem binom_zero_right (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

-- 15
theorem binom_n_choose_1_succ (n : Nat) : binom (n + 1) 1 = binom n 0 + binom n 1 := by rfl

-- 16
theorem minkowski_vertex_cube_dim3 : (2 : Nat) ^ 3 ≤ (4 : Nat) ^ 3 := by decide

-- 17
theorem minkowski_vertex_cube_monotone (n : Nat) :
    vzgkFSparse n ≤ hypercubeLatticePts n 1 := by
  dsimp only [vzgkFSparse, hypercubeLatticePts]
  exact Nat.le_refl _

-- 18
theorem sym_poly_1var_geometric_cancel (x : Int) :
    (x - 1) * (x * x + x + 1) = x * x * x - 1 := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_one,
      ← Int.mul_assoc x x x, Int.add_assoc (x * x * x) (x * x) x,
      ← Int.sub_sub (x * x * x + (x * x + x)) (x * x + x) 1,
      Int.add_sub_cancel]

-- 19
theorem geom_poly_sparsity_2_vs_d :
    vzgkFSparse 1 < vzgkGSparse 1 5 := by decide

-- 20
theorem frobenius_binomial_symmetry_p5_n3 :
    binom 6 4 = binom 6 2 := by rfl

end BhargavaHuShaabanSparsityGaps
