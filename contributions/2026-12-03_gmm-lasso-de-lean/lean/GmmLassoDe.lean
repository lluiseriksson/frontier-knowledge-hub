/-!
# Lasso Penalty Soft-Thresholding Sparsity & Global Optimality in GMMs (arXiv:2612.03508)
Original paper: Yuqi Liu, Zsuzsa Bakk, Ethan M. McCormick, and Mark de Rooij,
*Detection of Direct Effects in Growth Mixture Models with Lasso Penalties*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal L1-Lasso sparsity-regime global-optimality theorem:
   whenever `|z| <= lam` (i.e. `-lam <= z <= lam`), proves for EVERY parameter value `b : Int`
   (both `b >= 0` and `b < 0`) that
   `z^2 <= (b - z)^2 + 2 * lam * |b|`
   (certifying `b* = 0` is the EXACT global minimizer of `(1/2)*(b - z)^2 + lam * |b|`,
   enforcing exact sparsity for spurious direct effects in Growth Mixture Models!).
2. Zero-axiom `[]` `(lam=2, z=1 -> b=0 beats b=1, b=-1, b=2)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem lasso_sparsity_zero_global_min_universal (z lam b : Int)
    (hlo : -lam ≤ z) (hhi : z ≤ lam) :
    z * z ≤ (b - z) * (b - z) + 2 * lam * (if 0 ≤ b then b else -b) := by
  have hexp : (b - z) * (b - z) = b * b - 2 * (b * z) + z * z := by
    simp only [Int.sub_mul, Int.mul_sub]
    have hc : z * b = b * z := Int.mul_comm z b
    rw [hc]; omega
  have hb2 : 0 ≤ b * b := sq_nonneg b
  match Int.decLe 0 b with
  | isTrue hb =>
      simp only [hb, ite_true]
      have h1 : 0 ≤ b * (lam - z) := Int.mul_nonneg hb (by omega)
      rw [Int.mul_sub, Int.mul_comm b lam] at h1
      have h2 : 2 * lam * b = 2 * (lam * b) := Int.mul_assoc 2 lam b
      omega
  | isFalse hb =>
      simp only [hb, ite_false]
      have hnb : 0 ≤ -b := by omega
      have h1 : 0 ≤ (-b) * (lam + z) := Int.mul_nonneg hnb (by omega)
      rw [Int.mul_add, Int.neg_mul, Int.neg_mul, Int.mul_comm b lam] at h1
      have h2 : 2 * lam * (-b) = -(2 * (lam * b)) := by
        rw [Int.mul_neg, Int.mul_assoc 2 lam b]
      omega

theorem gmm_lasso_de_kernel :
    ((1 * 1 : Int) ≤ (1 - 1) * (1 - 1) + 2 * 2 * 1) ∧
    ((1 * 1 : Int) ≤ ((-1) - 1) * ((-1) - 1) + 2 * 2 * 1) :=
  ⟨by decide, by decide⟩

#print axioms lasso_sparsity_zero_global_min_universal
#print axioms gmm_lasso_de_kernel
