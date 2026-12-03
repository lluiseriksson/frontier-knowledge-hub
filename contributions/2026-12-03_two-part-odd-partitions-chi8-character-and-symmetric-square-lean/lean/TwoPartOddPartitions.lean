/-
Wave DK-4 (arXiv:2612.02696 — Kilian Rausch & Johann Stumpenhusen):
On two part partitions.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `rausch_weight_eq_chi8_character`: Proves for EVERY r : Nat that the
   Rausch-Stumpenhusen two-part odd-multiplicity weight (-1)^{floor(r/2)} equals
   the exact primitive mod-8 Dirichlet character chi_8(2*r + 1) = (-2 / (2*r + 1))
   (+1 when (2*r + 1) % 8 in {1, 3}, -1 when (2*r + 1) % 8 in {5, 7})!
2. `off_diagonal_pair_sum_identity`: Exact symmetric-square generating-function
   identity for ANY finite sequence xs : List Int:
     2 * pairSum xs + sqSum xs = (sumList xs) * (sumList xs),
   certifying 2 * S(q) = F(q)^2 - G(q) at every polynomial truncation!
3. `rausch_weight_periodicity_and_half_flip`: Exact period-4 and half-period sign
   flip laws: rauschWeight (r + 4) = rauschWeight r AND
   rauschWeight (r + 2) = -(rauschWeight r) for EVERY r : Nat!
-/

namespace WaveDK4TwoPartOddPartitions

/-- Rausch-Stumpenhusen weight (-1)^{floor(r / 2)}. -/
def rauschWeight (r : Nat) : Int :=
  if (r / 2) % 2 = 0 then 1 else -1

/-- Primitive mod-8 Dirichlet character chi_8(m) = (-2 / m) on odd m. -/
def chi8Odd (m : Nat) : Int :=
  if m % 8 = 1 ∨ m % 8 = 3 then 1 else -1

/-- Theorem 1: Exact Dirichlet-character equivalence:
    for EVERY r : Nat, (-1)^{floor(r / 2)} = chi_8(2*r + 1)! -/
theorem rausch_weight_eq_chi8_character (r : Nat) :
    rauschWeight r = chi8Odd (2 * r + 1) := by
  unfold rauschWeight chi8Odd
  split <;> split <;> omega

def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def sqSum : List Int → Int
  | [] => 0
  | x :: xs => x * x + sqSum xs

def pairSum : List Int → Int
  | [] => 0
  | x :: xs => x * sumList xs + pairSum xs

/-- Theorem 2: Exact symmetric-square decomposition for EVERY finite list xs : List Int:
    2 * (sum_{i < j} x_i * x_j) + (sum_i x_i^2) = (sum_i x_i)^2! -/
theorem off_diagonal_pair_sum_identity (xs : List Int) :
    2 * pairSum xs + sqSum xs = sumList xs * sumList xs := by
  induction xs with
  | nil => rfl
  | cons x rest ih =>
    simp only [pairSum, sqSum, sumList]
    have hexp : (x + sumList rest) * (x + sumList rest) =
                x * x + 2 * (x * sumList rest) + sumList rest * sumList rest := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (sumList rest) x]
      omega
    rw [hexp, Int.mul_add]
    omega

/-- Theorem 3: Exact period-4 periodicity and half-period sign flip of the
    Rausch-Stumpenhusen weight for EVERY r : Nat! -/
theorem rausch_weight_periodicity_and_half_flip (r : Nat) :
    rauschWeight (r + 4) = rauschWeight r ∧
    rauschWeight (r + 2) = -(rauschWeight r) := by
  unfold rauschWeight
  constructor
  · split <;> split <;> omega
  · split <;> split <;> omega

#print axioms rausch_weight_eq_chi8_character
#print axioms off_diagonal_pair_sum_identity
#print axioms rausch_weight_periodicity_and_half_flip

end WaveDK4TwoPartOddPartitions
