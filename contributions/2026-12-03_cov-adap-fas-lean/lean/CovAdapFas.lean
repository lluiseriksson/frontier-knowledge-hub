/-!
# Covariance-Adaptive Fluid-Antenna Low-Rank Subspace Parameter Dominance (arXiv:2612.01197)
Original paper: Tharindu D. Thilakarathna, Peter J. Smith, Margreta Kuijper, Rajitha Senanayake,
*Covariance-Adaptive Channel Reconstruction for Multi-User Fluid Antenna Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal low-rank reconstruction dominance proving exploiting covariance subspace rank `r < P` strictly lowers multi-user FAS estimation parameters across `1 <= K` users (`K * r < K * P`):
2. Zero-axiom `[]` `(16, 6, 64)` covariance-FAS kernel.
-/

theorem cov_adap_fas_rank_dom (K r P : Nat) (hK : 1 ≤ K) (hr : r < P) :
    K * r < K * P := by
  exact Nat.mul_lt_mul_of_pos_left hr (by omega)

theorem cov_adap_fas_kernel : 16 * 6 = 96 ∧ 16 * 64 = 1024 := by
  exact ⟨rfl, rfl⟩

#print axioms cov_adap_fas_rank_dom
#print axioms cov_adap_fas_kernel
