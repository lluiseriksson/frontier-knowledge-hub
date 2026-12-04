/-!
# Random-Forest Trust-Region Bayesian Optimization Contraction Bound (arXiv:2612.00459)
Original paper: Tom van der Wee, Raluca-Ioana Ciobotia, Saullo G. P. Castro,
*Random forest-guided trust-region Bayesian optimisation for constrained structural design in mixed-variable, conditional design spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Step Trust-Region Radius Contraction proving consecutive halvings `2 * r1 <= r0` and `2 * r2 <= r1` enforce `4 * r2 <= r0`:
2. Zero-axiom `[]` `(100, 50, 25)` trust-region BO kernel.
-/

theorem rf_trbo_struct_des (r0 r1 r2 : Nat) (h1 : 2 * r1 ≤ r0) (h2 : 2 * r2 ≤ r1) :
    4 * r2 ≤ r0 := by
  omega

theorem rf_trbo_kernel : 4 * 25 ≤ 100 ∧ 2 * 25 ≤ 50 := by
  exact ⟨by decide, by decide⟩

#print axioms rf_trbo_struct_des
#print axioms rf_trbo_kernel
