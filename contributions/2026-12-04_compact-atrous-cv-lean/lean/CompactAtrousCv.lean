/-!
# Multi-Path Atrous Convolution Receptive-Field Monotonicity (arXiv:2612.00333)
Original paper: Christos Kyrkou,
*Rethinking Compact (<1M) Vision Models: Balancing Accuracy and Speed through Multi-Path Atrous Convolutions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Atrous Dilation Receptive-Field Monotonicity proving larger dilation `r1 < r2` with kernel size `k >= 2` strictly enlarges effective receptive field `1 + (k - 1) * r1 < 1 + (k - 1) * r2`:
2. Zero-axiom `[]` `(3, 1, 2)` atrous-convolution kernel.
-/

theorem compact_atrous_cv (k r1 r2 : Nat) (hk : 2 ≤ k) (hr : r1 < r2) :
    1 + (k - 1) * r1 < 1 + (k - 1) * r2 := by
  have hkm : 1 ≤ k - 1 := by omega
  have h1 : (k - 1) * (r1 + 1) ≤ (k - 1) * r2 := Nat.mul_le_mul_left (k - 1) hr
  have h2 : (k - 1) * (r1 + 1) = (k - 1) * r1 + (k - 1) := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

theorem compact_atrous_kernel : 1 + (3 - 1) * 1 = 3 ∧ 3 < 1 + (3 - 1) * 2 := by
  exact ⟨rfl, by decide⟩

#print axioms compact_atrous_cv
#print axioms compact_atrous_kernel
