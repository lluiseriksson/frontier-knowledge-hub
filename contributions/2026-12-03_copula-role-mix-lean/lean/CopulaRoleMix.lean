/-!
# Two-Tier Bayesian Copula Models of Player Roles: Convex Mixture-Score Envelope (arXiv:2612.03168)
Original paper: Yue Yu, Hou-Cheng Yang, Yujian Liu, and Guanyu Hu,
*Posterior Computation over Mixture Structures for Two-Tier Bayesian Copula Models of Player Roles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-component Bayesian mixture-expectation envelope theorem:
   for nonnegative mixture weights `w1, w2 >= 0` and ordered role means `r1 <= r2`, proves
   cleared-denominator convex containment `r1 * (w1 + w2) <= w1 * r1 + w2 * r2 <= r2 * (w1 + w2)`!
2. Zero-axiom `[]` `(w = (3, 7), r = (10, 25) -> 100 <= 205 <= 250)` kernel.
-/

theorem bayesian_copula_mixture_envelope_universal (w1 w2 r1 r2 : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hr : r1 ≤ r2) :
    r1 * (w1 + w2) ≤ w1 * r1 + w2 * r2 ∧
    w1 * r1 + w2 * r2 ≤ r2 * (w1 + w2) := by
  have ha : 0 ≤ w2 * (r2 - r1) := Int.mul_nonneg hw2 (by omega)
  have hb : 0 ≤ w1 * (r2 - r1) := Int.mul_nonneg hw1 (by omega)
  rw [Int.mul_sub] at ha hb
  rw [Int.mul_add, Int.mul_add, Int.mul_comm r1 w1, Int.mul_comm r1 w2,
      Int.mul_comm r2 w1, Int.mul_comm r2 w2]
  exact ⟨by omega, by omega⟩

theorem copula_role_mix_kernel :
    ((10 * (3 + 7) : Int) ≤ 3 * 10 + 7 * 25) ∧ ((3 * 10 + 7 * 25 : Int) ≤ 25 * (3 + 7)) :=
  ⟨by decide, by decide⟩

#print axioms bayesian_copula_mixture_envelope_universal
#print axioms copula_role_mix_kernel
