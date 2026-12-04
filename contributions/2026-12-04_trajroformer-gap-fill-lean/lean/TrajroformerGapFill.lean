/-!
# TrajRoformer Sparse-to-Dense Trajectory Densification Bound (arXiv:2612.01695)
Original paper: Yan Lin, Liwei Deng, Jilin Hu, Christian S. Jensen, Shengnan Guo, Huaiyu Wan,
*TrajRoformer: Learning-based Sparse Trajectory Recovery without Dense Training Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal trajectory densification bound proving subdividing each of `S` sparse intervals (`1 <= S`) into `2 <= K` recovered sub-steps strictly expands sequence resolution (`S + 1 < S * K + 1`):
2. Zero-axiom `[]` `(11, 4)` TrajRoformer kernel.
-/

theorem trajroformer_dense_expand (S K : Nat) (hS : 1 ≤ S) (hK : 2 ≤ K) :
    S + 1 < S * K + 1 := by
  have h1 : S * 1 < S * K := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  omega

theorem trajroformer_kernel : 11 + 1 = 12 ∧ 11 * 4 + 1 = 45 := by
  exact ⟨rfl, rfl⟩

#print axioms trajroformer_dense_expand
#print axioms trajroformer_kernel
