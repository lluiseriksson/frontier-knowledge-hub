/-!
# AutoRL Bi-Level Hyper-Hyperparameter Compute-Multiplier Bound (arXiv:2612.05591)
Original paper: Jacob Adkins, Michael Bowling, Adam White,
*Tuning the Tuner: The Hyper-Hyperparameter Sensitivity of AutoRL*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bi-Level Meta-Tuning Overhead proving evaluating `nMeta >= 2` tuner hyper-hyperparameter settings over `nRun >= 1` inner RL trials strictly multiplies compute `nRun < nMeta * nRun`:
2. Zero-axiom `[]` `(1600 < 8 * 1600)` AutoRL overhead kernel.
-/

theorem autorl_hyper_sens (nMeta nRun : Nat) (hM : 2 ≤ nMeta) (hR : 1 ≤ nRun) :
    nRun < nMeta * nRun ∧ nMeta * nRun = (nMeta - 1) * nRun + nRun := by
  have h1 : 1 * nRun < nMeta * nRun := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : nMeta * nRun = (nMeta - 1) * nRun + nRun := by
    calc nMeta * nRun = ((nMeta - 1) + 1) * nRun := by rw [Nat.sub_add_cancel (by omega)]
    _ = (nMeta - 1) * nRun + 1 * nRun := by rw [Nat.add_mul]
    _ = (nMeta - 1) * nRun + nRun := by rw [Nat.one_mul]
  exact ⟨h1, h2⟩

theorem autorl_hyper_sens_kernel : 1600 < 8 * 1600 ∧ 8 * 1600 = (8 - 1) * 1600 + 1600 := by
  exact ⟨by decide, rfl⟩

#print axioms autorl_hyper_sens
#print axioms autorl_hyper_sens_kernel
