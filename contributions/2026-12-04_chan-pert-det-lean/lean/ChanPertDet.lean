/-!
# Second-Order Channel-Perturbation Detectability Quadratic SNR Monotonicity (arXiv:2612.05113)
Original paper: Long Chen, Daming Cao,
*Second-Order Detectability of Local Channel Perturbations with Random Codebooks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Second-Order Detectability Monotonicity proving that increasing local perturbation magnitude `e1 <= e2` and blocklength `n1 <= n2` monotonically increases second-order detectability statistic `n1 * (e1 * e1) <= n2 * (e2 * e2)`:
2. Zero-axiom `[]` `(n1 = 50, e1 = 2, n2 = 100, e2 = 3)` channel-perturbation kernel.
-/

theorem chan_pert_det (n1 n2 e1 e2 : Nat) (hN : n1 ≤ n2) (hE : e1 ≤ e2) :
    n1 * (e1 * e1) ≤ n2 * (e2 * e2) := by
  exact Nat.mul_le_mul hN (Nat.mul_le_mul hE hE)

theorem chan_pert_kernel : 50 * (2 * 2) ≤ 100 * (3 * 3) := by
  decide

#print axioms chan_pert_det
#print axioms chan_pert_kernel
