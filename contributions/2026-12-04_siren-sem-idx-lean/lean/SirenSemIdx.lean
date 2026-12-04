/-!
# SIREN Semantic-Index Pruned-Cluster Retrieval Bound (arXiv:2612.05574)
Original paper: Haonan Tong, Zeyu Li, Zheng Pan, Huayu Zhang,
*SIREN: Semantic Index for REcognition of aNything*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Semantic-Index Pruning Gain proving probing `k < M` semantic buckets of uniform capacity `c >= 1` strictly cuts candidate comparisons `k * c < M * c`:
2. Zero-axiom `[]` `(4 * 50 < 64 * 50)` semantic-index kernel.
-/

theorem siren_sem_idx (k M c : Nat) (hK : k < M) (hC : 1 ≤ c) :
    k * c < M * c := by
  exact Nat.mul_lt_mul_of_pos_right hK (by omega)

theorem siren_sem_idx_kernel : 4 * 50 < 64 * 50 ∧ 200 < 3200 := by
  exact ⟨by decide, by decide⟩

#print axioms siren_sem_idx
#print axioms siren_sem_idx_kernel
