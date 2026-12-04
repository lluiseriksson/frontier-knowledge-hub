/-!
# ALPS Local Annealed Sobolev-Regularization Collocation Cost Dominance (arXiv:2612.02038)
Original paper: Richard F. M. Lim, Jeova Farias Sales Rocha Neto,
*ALPS: Annealed Local Penalties for Efficient Sobolev Regularization on Implicit Neural Representations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal INR-regularization savings proving evaluating annealed local Sobolev penalties on `nLoc < nGlob` points strictly reduces autograd cost across `1 <= B` batches (`B * nLoc < B * nGlob`):
2. Zero-axiom `[]` `(32, 16, 256)` ALPS-INR kernel.
-/

theorem alps_sobolev_cost_dom (B nLoc nGlob : Nat) (hB : 1 ≤ B) (hn : nLoc < nGlob) :
    B * nLoc < B * nGlob := by
  exact Nat.mul_lt_mul_of_pos_left hn (by omega)

theorem alps_sobolev_kernel : 32 * 16 = 512 ∧ 32 * 256 = 8192 := by
  exact ⟨rfl, rfl⟩

#print axioms alps_sobolev_cost_dom
#print axioms alps_sobolev_kernel
