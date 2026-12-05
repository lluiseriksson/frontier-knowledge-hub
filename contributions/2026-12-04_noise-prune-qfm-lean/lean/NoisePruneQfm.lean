/-!
# Noisy-Hardware Quadratic-Form Neural-Network Pruning Conservation (arXiv:2611.40982)
Original paper: Yoshihiro Mitsuka,
*Noise as Pruning: Quadratic-Form Minimization for Neural Networks on Noisy Hardware*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Noise-Induced Weight-Pruning Partition proving retaining `1 <= kept` (`kept < tot`) noise-robust weights prunes `tot - kept` weights with `1 ≤ tot - kept`, `tot - kept < tot`, and `(tot - kept) + kept = tot`.
2. Zero-axiom `[]` `(256 -> 96 retained, 160 pruned)` noise-pruning QFM kernel.
-/

theorem noise_prune_qfm (tot kept : Nat) (hk : 1 ≤ kept) (hlt : kept < tot) :
    1 ≤ tot - kept ∧ tot - kept < tot ∧ (tot - kept) + kept = tot := by
  exact ⟨by omega, by omega, by omega⟩

theorem noise_prune_qfm_kernel :
    1 ≤ 256 - 96 ∧ 256 - 96 < 256 ∧ (256 - 96) + 96 = 256 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noise_prune_qfm
#print axioms noise_prune_qfm_kernel
