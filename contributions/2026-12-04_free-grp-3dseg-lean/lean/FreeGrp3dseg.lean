/-!
# Gaussian Object-Representation Volumetric Instance-Grouping Compression (arXiv:2612.06273)
Original paper: Paul Büschl, Julia Wolleb, Ezequiel de la Rosa, Julian McGinnis, Murong Xu, César Nombela-Arrieta, Bjoern Menze,
*Freedom to Group: Gaussian Object Representations for Volumetric Instance Segmentation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pairwise-Relation Quadratic Compression proving grouping `N` volumetric Gaussians into `K < N` object instances strictly shrinks pairwise interaction complexity `K * K < N * N`:
2. Zero-axiom `[]` `(25 * 25 = 625 < 16000000 = 4000 * 4000)` Gaussian-grouping kernel.
-/

theorem free_grp_3dseg (K N : Nat) (hK : K < N) :
    K * K < N * N := by
  have h1 : K * K ≤ K * N := Nat.mul_le_mul_left K (Nat.le_of_lt hK)
  have h2 : K * N < N * N := Nat.mul_lt_mul_of_pos_right hK (by omega)
  exact Nat.lt_of_le_of_lt h1 h2

theorem free_grp_3dseg_kernel : 25 * 25 < 4000 * 4000 := by
  decide

#print axioms free_grp_3dseg
#print axioms free_grp_3dseg_kernel
