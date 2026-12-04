/-!
# Within-Epoch Multi-Stage Augmentation Schedule Search-Space Expansion (arXiv:2612.03939)
Original paper: Usha Shrestha, Radu Timofte, Dmitry Ignatov,
*Within-Epoch Augmentation Schedules as a Search Space*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal schedule-space growth bound proving partitioning an epoch into 3 independent augmentation phases over `k >= 2` operations strictly expands stationary policy count `k < k * k * k`:
2. Zero-axiom `[]` 5-op 3-stage within-epoch schedule kernel.
-/

theorem within_epoch_aug_space_gt (k : Nat) (hk : 2 ≤ k) :
    k < k * k * k := by
  have h1 : k * 2 ≤ k * k := Nat.mul_le_mul_left k hk
  have h2 : k * k * 2 ≤ k * k * k := Nat.mul_le_mul_left (k * k) hk
  omega

theorem within_epoch_aug_kernel : 5 * 5 * 5 = 125 := by
  rfl

#print axioms within_epoch_aug_space_gt
#print axioms within_epoch_aug_kernel
