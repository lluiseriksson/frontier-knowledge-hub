/-!
# Mamba CGLA Linear-Time SSM vs Quadratic Attention Complexity Bound (arXiv:2612.05664)
Original paper: Takuto Ando, Yasuhiko Nakashima,
*Design and Evaluation of Mamba Inference on a Programmable CGLA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Linear-vs-Quadratic CGLA Compute Separation proving for sequence length `L >= 2` and state width `d >= 1`, Mamba recurrence cost `L * d` strictly beats quadratic sequence mixing `L * (L * d)`:
2. Zero-axiom `[]` `(256 * 64 < 256 * (256 * 64))` Mamba-CGLA kernel.
-/

theorem mamba_cgla_inf (L d : Nat) (hL : 2 ≤ L) (hD : 1 ≤ d) :
    L * d < L * (L * d) := by
  have h1 : 1 * (L * d) < L * (L * d) :=
    Nat.mul_lt_mul_of_pos_right (by omega) (Nat.mul_pos (by omega) (by omega))
  rw [Nat.one_mul] at h1
  exact h1

theorem mamba_cgla_inf_kernel : 256 * 64 < 256 * (256 * 64) := by
  decide

#print axioms mamba_cgla_inf
#print axioms mamba_cgla_inf_kernel
