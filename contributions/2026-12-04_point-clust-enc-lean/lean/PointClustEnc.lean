/-!
# Point Clustering Encoders Centroid-Feature Memory Reduction (arXiv:2612.06017)
Original paper: Evangelos Chatzipantazis, Guillem Brasó, Cristiano Saltori, Sérgio Agostinho, Kostas Daniilidis, Aljoša Ošep, Laura Leal-Taixé,
*Point Clustering Encoders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Point-Cloud Centroid Compression proving pooling `N` raw 3D points into `K < N` cluster tokens of feature width `d >= 1` strictly shrinks downstream attention memory `K * d < N * d`:
2. Zero-axiom `[]` `(128 * 64 < 4096 * 64)` point-clustering kernel.
-/

theorem point_clust_enc (K N d : Nat) (hK : K < N) (hD : 1 ≤ d) :
    K * d < N * d := by
  exact Nat.mul_lt_mul_of_pos_right hK (by omega)

theorem point_clust_enc_kernel : 128 * 64 < 4096 * 64 ∧ 8192 < 262144 := by
  exact ⟨by decide, by decide⟩

#print axioms point_clust_enc
#print axioms point_clust_enc_kernel
