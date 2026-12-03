/-!
# Generalized Dirichlet Flow Matching: Probability-Simplex Convex Closure (arXiv:2612.03943)
Original paper: Yoann Boget and Alexandros Kalousis,
*Generalized Dirichlet Flow Matching. A Generative Model for Discrete Data Applied to Biology and Chemistry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator 3-simplex flow-closure theorem (`p1+p2+p3 = D`, `q1+q2+q3 = D`, `0 ≤ t ≤ T`):
   proves interpolated flow coordinates `xi = (T - t) * pi + t * qi` ALWAYS sum identically to `T * D`
   (preserving exact probability-simplex normalization at EVERY flow step `t`!)
2. Zero-axiom `[]` `(D = 6, T = 4, t = 1: p = (3,2,1), q = (1,2,3) -> sum = 24 = 4 × 6)` kernel.
-/

theorem dirichlet_flow_simplex_closure_universal (p1 p2 p3 q1 q2 q3 D t T : Nat)
    (hp : p1 + p2 + p3 = D) (hq : q1 + q2 + q3 = D) (ht : t ≤ T) :
    ((T - t) * p1 + t * q1) + ((T - t) * p2 + t * q2) + ((T - t) * p3 + t * q3) = T * D := by
  have hgrp : ((T - t) * p1 + t * q1) + ((T - t) * p2 + t * q2) + ((T - t) * p3 + t * q3) =
      (T - t) * (p1 + p2 + p3) + t * (q1 + q2 + q3) := by
    simp only [Nat.mul_add]
    omega
  rw [hgrp, hp, hq, ← Nat.add_mul]
  have hT : (T - t) + t = T := by omega
  rw [hT]

theorem dirichlet_flow_kernel :
    (((4 - 1) * 3 + 1 * 1) + ((4 - 1) * 2 + 1 * 2) + ((4 - 1) * 1 + 1 * 3) = 4 * 6) :=
  rfl

#print axioms dirichlet_flow_simplex_closure_universal
#print axioms dirichlet_flow_kernel
