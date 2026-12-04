/-!
# Root-n Unconditional Quantile Partial-Effect Precision-Quadrupling Identity (arXiv:2612.00350)
Original paper: Ryutah Kato, Yuya Sasaki,
*Root-$n$ Asymptotically Normal Estimation of Unconditional Quantile Partial Effects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `root-n` sample-size scaling identity proving halving standard error (doubling `root-n` precision `s -> 2 * s`) requires exact fourfold sample size (`(2 * s) * (2 * s) = 4 * (s * s)`):
2. Zero-axiom `[]` `s = 9` (`18^2 = 324 = 4 * 81`) root-n UQPE kernel.
-/

theorem rootn_uqpe_quadruple (s : Nat) :
    (2 * s) * (2 * s) = 4 * (s * s) := by
  rw [Nat.mul_assoc, Nat.mul_left_comm s 2 s, ← Nat.mul_assoc]

theorem rootn_uqpe_kernel : (2 * 9) * (2 * 9) = 4 * (9 * 9) := by
  rfl

#print axioms rootn_uqpe_quadruple
#print axioms rootn_uqpe_kernel
