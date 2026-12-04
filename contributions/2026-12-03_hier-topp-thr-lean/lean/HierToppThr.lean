/-!
# Hierarchical Top-`p` Sampling: Sharp `1 - 1/d` Reachability Threshold Monotonicity (arXiv:2612.03769)
Original paper: Sixian Zeng,
*Keeping More Answers Can Lower Single-Draw Accuracy in Hierarchical Top-p Sampling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sharp-threshold monotonicity theorem (`3 ≤ d`, `thr(d) = (d - 1) / d`):
   proves cleared-denominator strict ascent `(d - 1) * (d + 1) < d * d` (i.e. `1 - 1/d < 1 - 1/(d+1)`)
   AND exact algebraic identity `d * d - (d - 1) * (d + 1) = 1`!
2. Zero-axiom `[]` `(d = 3 -> 2/3 < 3/4 < 4/5 < 1; 3*3 - 2*4 = 1)` kernel.
-/

theorem hier_topp_threshold_monotone_universal (d : Nat) (hd : 3 ≤ d) :
    (d - 1) * (d + 1) < d * d ∧ d * d - (d - 1) * (d + 1) = 1 := by
  obtain ⟨k, rfl⟩ : ∃ k, d = k + 1 := ⟨d - 1, by omega⟩
  have h1 : k + 1 - 1 = k := by omega
  rw [h1]
  have heq : (k + 1) * (k + 1) = k * (k + 2) + 1 := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  have h2 : k + 1 + 1 = k + 2 := by omega
  rw [h2]
  exact ⟨by omega, by omega⟩

theorem hier_topp_thr_kernel :
    ((3 - 1) * (3 + 1) < 3 * 3) ∧ (3 * 3 - (3 - 1) * (3 + 1) = 1) :=
  ⟨by decide, rfl⟩

#print axioms hier_topp_threshold_monotone_universal
#print axioms hier_topp_thr_kernel
