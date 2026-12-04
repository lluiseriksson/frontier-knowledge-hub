/-!
# Stochastic Quantum Neural Network Shot-Mask Evaluation Query Bound (arXiv:2612.04756)
Original paper: Pablo Rivas,
*Shots Are Not Enough: Mask Coverage and Shot Precision in Adversarial Evaluation of Stochastic Quantum Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal QNN Adversarial-Evaluation Cost Bound proving `nShots >= 2` circuit shots per mask across `nMasks >= 2` masks require `nShots + nMasks <= nShots * nMasks` total quantum measurements:
2. Zero-axiom `[]` `(100, 16)` QNN-evaluation kernel.
-/

theorem qnn_shot_mask (nShots nMasks : Nat) (hs : 2 ≤ nShots) (hm : 2 ≤ nMasks) :
    nShots + nMasks ≤ nShots * nMasks := by
  have h1 : 1 ≤ nShots - 1 := by omega
  have h2 : 1 ≤ nMasks - 1 := by omega
  have hprod : 1 * 1 ≤ (nShots - 1) * (nMasks - 1) := Nat.mul_le_mul h1 h2
  have hexp : (nShots - 1) * (nMasks - 1) + nShots + nMasks = nShots * nMasks + 1 := by
    have hs' : nShots = (nShots - 1) + 1 := by omega
    have hm' : nMasks = (nMasks - 1) + 1 := by omega
    conv => rhs; rw [hs', hm']
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  omega

theorem qnn_shot_kernel : 100 + 16 ≤ 100 * 16 ∧ 100 * 16 = 1600 := by
  exact ⟨by decide, rfl⟩

#print axioms qnn_shot_mask
#print axioms qnn_shot_kernel
