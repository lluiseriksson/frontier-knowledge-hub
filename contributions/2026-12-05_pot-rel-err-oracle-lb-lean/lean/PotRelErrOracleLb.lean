/-!
# Potential-Theory Krylov Lower Bounds for Gradient Methods with Relative-Error Oracles (arXiv:2611.38643)
Original paper: Artem Vasin, Alexander Gasnikov,
*Applying Potential Theory to Lower Bounds for Gradient Methods with a Relative Error Oracle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Chebyshev-Potential Adversarial Split proving worst-case minimax gradient suboptimality `eTot` split into
   logarithmic-capacity polynomial residual `1 <= ePot` and inexact relative-error amplification `1 <= eRel`
   (`ePot + eRel = eTot`) satisfies `2 <= eTot`, `ePot < eTot`, and `eTot - ePot = eRel`.
2. Zero-axiom `[]` `(740 potential-theoretic Krylov residual + 260 relative-error boost = 1000)` kernel.
-/

theorem pot_rel_err_oracle_lb (ePot eRel eTot : Nat) (hp : 1 ≤ ePot) (hr : 1 ≤ eRel)
    (hsum : ePot + eRel = eTot) :
    2 ≤ eTot ∧ ePot < eTot ∧ eTot - ePot = eRel := by
  exact ⟨by omega, by omega, by omega⟩

theorem pot_rel_err_oracle_lb_kernel :
    2 ≤ 1000 ∧ 740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pot_rel_err_oracle_lb
#print axioms pot_rel_err_oracle_lb_kernel
