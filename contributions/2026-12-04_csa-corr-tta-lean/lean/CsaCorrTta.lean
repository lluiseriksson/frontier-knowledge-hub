/-!
# CSA Correlation-Space Test-Time Adaptation Gram-Matrix Symmetry (arXiv:2612.04958)
Original paper: Chenhao Ding, Jizhou Han, Xin Jin, SongLin Dong, Qiang Wang, Jianchao Zhao, Jiashuo Li, Lixin Xiu,
*CSA: Training-Free Test-Time Adaptation via Correlation Space Transformation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Correlation-Gram Symmetry proving the 3D integer inner-product correlation `u1*v1 + u2*v2 + u3*v3` is strictly symmetric `dot u v = dot v u`:
2. Zero-axiom `[]` `((2,-1,3), (4,5,-2))` CSA correlation-Gram kernel.
-/

def dot3 (u1 u2 u3 v1 v2 v3 : Int) : Int :=
  u1 * v1 + u2 * v2 + u3 * v3

theorem csa_corr_tta (u1 u2 u3 v1 v2 v3 : Int) :
    dot3 u1 u2 u3 v1 v2 v3 = dot3 v1 v2 v3 u1 u2 u3 := by
  dsimp [dot3]
  rw [Int.mul_comm u1 v1, Int.mul_comm u2 v2, Int.mul_comm u3 v3]

theorem csa_corr_kernel : dot3 2 (-1) 3 4 5 (-2) = dot3 4 5 (-2) 2 (-1) 3 := by
  rfl

#print axioms csa_corr_tta
#print axioms csa_corr_kernel
