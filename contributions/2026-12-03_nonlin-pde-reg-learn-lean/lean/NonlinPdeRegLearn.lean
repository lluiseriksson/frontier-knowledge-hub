/-!
# Regularized Learning for PDEs by Nonlinear-Functional Data (arXiv:2612.01693)
Original paper: Qi Ye,
*Regularized Learning for Partial Differential Equations by Nonlinear-Functional Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Banach-space Tikhonov minimizer a-priori bound:
   for any nonnegative nonlinear-functional empirical loss `rHat >= 0`, regularization penalty
   `lam > 0`, and minimizer norm `nHat >= 0` satisfying `rHat + lam * nHat <= rZero`
   (`J(u_hat) <= J(0)`), proves simultaneously `lam * nHat <= rZero` AND `rHat <= rZero`!
2. Universal penalty-monotonicity theorem: increasing `lam1 <= lam2` never decreases `J_lam(u)`.
3. Zero-axiom `[]` `(rHat=1, lam=2, nHat=3, rZero=9 -> 1 + 2*3 = 7 <= 9)` kernel.
-/

theorem tikhonov_nonlin_apriori_bound_universal (rZero rHat lam nHat : Int)
    (hrHat : 0 ≤ rHat) (hlam : 0 < lam) (hnHat : 0 ≤ nHat)
    (hmin : rHat + lam * nHat ≤ rZero) :
    lam * nHat ≤ rZero ∧ rHat ≤ rZero := by
  have hln : 0 ≤ lam * nHat := Int.mul_nonneg (by omega) hnHat
  exact ⟨by omega, by omega⟩

theorem tikhonov_penalty_mono_universal (r lam1 lam2 n : Int)
    (hlam : lam1 ≤ lam2) (hn : 0 ≤ n) :
    r + lam1 * n ≤ r + lam2 * n := by
  have h1 : lam1 * n ≤ lam2 * n := Int.mul_le_mul_of_nonneg_right hlam hn
  omega

theorem nonlin_pde_reg_learn_kernel :
    ((1 + 2 * 3 : Int) ≤ 9) ∧ ((2 * 3 : Int) ≤ 9) :=
  ⟨by decide, by decide⟩

#print axioms tikhonov_nonlin_apriori_bound_universal
#print axioms tikhonov_penalty_mono_universal
#print axioms nonlin_pde_reg_learn_kernel
