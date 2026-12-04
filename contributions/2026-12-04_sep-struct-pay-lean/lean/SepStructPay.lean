/-!
# Separable-Structure Parameter Crossing Threshold `m + n < m * n` (arXiv:2612.05764)
Original paper: Dowling Wong, Markus Klute,
*When Does Separable Structure Pay? Restriction Cost and a Predicted Crossing Size in Noise-Weighted Reconstruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Separable-Factorization Crossing Bound proving for every grid `m >= 2` and `n >= 3`, separable rank-1 parameterization strictly saves degrees of freedom over unrestricted reconstruction: `m + n < m * n`:
2. Zero-axiom `[]` `(2 + 3 = 5 < 6 = 2 * 3, 16 + 16 = 32 < 256)` separable-crossing kernel.
-/

theorem sep_struct_pay (m n : Nat) (hM : 2 ≤ m) (hN : 3 ≤ n) :
    m + n < m * n := by
  have hA : (m - 1) * (n - 1) ≥ 1 * 2 := Nat.mul_le_mul (by omega) (by omega)
  have hExp : m * n = (m - 1) * (n - 1) + m + n - 1 := by
    have h1 : m = (m - 1) + 1 := by omega
    have h2 : n = (n - 1) + 1 := by omega
    calc m * n = ((m - 1) + 1) * ((n - 1) + 1) := by rw [← h1, ← h2]
    _ = (m - 1) * ((n - 1) + 1) + 1 * ((n - 1) + 1) := by rw [Nat.add_mul]
    _ = ((m - 1) * (n - 1) + (m - 1) * 1) + ((n - 1) + 1) := by rw [Nat.mul_add, Nat.one_mul]
    _ = (m - 1) * (n - 1) + m + n - 1 := by rw [Nat.mul_one]; omega
  omega

theorem sep_struct_pay_kernel : 2 + 3 < 2 * 3 ∧ 16 + 16 < 16 * 16 := by
  exact ⟨by decide, by decide⟩

#print axioms sep_struct_pay
#print axioms sep_struct_pay_kernel
