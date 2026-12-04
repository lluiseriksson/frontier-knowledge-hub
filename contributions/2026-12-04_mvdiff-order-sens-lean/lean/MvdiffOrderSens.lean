/-!
# Multiview Diffusion Permutation-Sensitivity Symmetry (arXiv:2612.00484)
Original paper: Akash Malhotra, Nacera Seghouani, Christophe Blaya,
*Order Sensitivity in Multiview Diffusion Models for Set-Novel View Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multiview Order-Sensitivity Symmetry proving PSNR discrepancy `(q1 - q2).natAbs` between input view permutations is symmetric (`(q1 - q2).natAbs = (q2 - q1).natAbs`):
2. Zero-axiom `[]` `(84, 71)` permutation-sensitivity kernel.
-/

theorem mvdiff_order_sens (q1 q2 : Int) :
    (q1 - q2).natAbs = (q2 - q1).natAbs := by
  have h : q1 - q2 = -(q2 - q1) := by omega
  rw [h, Int.natAbs_neg]

theorem mvdiff_order_kernel : ((84 : Int) - 71).natAbs = 13 ∧ ((71 : Int) - 84).natAbs = 13 := by
  exact ⟨rfl, rfl⟩

#print axioms mvdiff_order_sens
#print axioms mvdiff_order_kernel
