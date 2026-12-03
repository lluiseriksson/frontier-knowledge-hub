/-!
# Statistical Limits of Multi-Head Attention: Fixed-Width Head-Dimension Trade-Off (arXiv:2612.02751)
Original paper: Shai Zucker, Fei Lu, and Inbar Seroussi,
*Statistical Limits in Learning Multi-Head Attention Interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-head width-conservation theorem (`H1 * d1 = H2 * d2`, `0 < H1 < H2`, `0 < d2`):
   proves increasing attention-head count at fixed model dimension strictly forces narrower per-head
   representation dimension (`d2 < d1`)!
2. Zero-axiom `[]` `(d_model = 768: 4×192 = 12×64 -> 64 < 192)` kernel.
-/

theorem mha_head_dimension_tradeoff_universal (H1 d1 H2 d2 : Nat)
    (_hH1 : 0 < H1) (hd2 : 0 < d2) (hH : H1 < H2) (heq : H1 * d1 = H2 * d2) :
    d2 < d1 := by
  have hlt : H1 * d2 < H2 * d2 := Nat.mul_lt_mul_of_pos_right hH hd2
  rcases Nat.lt_or_ge d2 d1 with h | h
  · exact h
  · have hle : H1 * d1 ≤ H1 * d2 := Nat.mul_le_mul_left H1 h
    omega

theorem mha_head_dim_kernel :
    (4 * 192 = 12 * 64) ∧ (64 < 192) :=
  ⟨rfl, by decide⟩

#print axioms mha_head_dimension_tradeoff_universal
#print axioms mha_head_dim_kernel
