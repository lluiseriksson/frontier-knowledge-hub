/-!
# DLS3D Dynamic ViT Layer-Selection Multi-View Compute Savings Identity (arXiv:2612.03469)
Original paper: Danish Nazir, Muhammad Haris Bin Amir, Lucas Gornhardt, Jan Piewek, Thorsten Bagdonat, Tim Fingscheidt,
*Efficient Multi-View 3D Perception by Dynamic Layer Selection (DLS3D)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-view layer-skipping savings proving executing `ls <= lt` selected ViT layers across `V` surround camera views saves exact `V * (lt - ls)` transformer-block evaluations:
2. Zero-axiom `[]` 6-view 24-to-14-layer DLS3D kernel.
-/

theorem dls3d_layer_skip_savings (V ls lt : Nat) (h : ls ≤ lt) :
    V * lt - V * ls = V * (lt - ls) := by
  have h1 : V * ls + V * (lt - ls) = V * lt := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem dls3d_kernel : 6 * 24 - 6 * 14 = 6 * (24 - 14) := by
  rfl

#print axioms dls3d_layer_skip_savings
#print axioms dls3d_kernel
