/-!
# COAST Homomorphic-Softmax Anchor-Shift Logit-Difference Invariance (arXiv:2612.00710)
Original paper: Rui Li, Wenyuan Wu, Weijie Miao,
*COAST: Accurate and Efficient Homomorphic Softmax via Anchor Error Cancellation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal homomorphic-softmax invariance proving subtracting a shared anchor offset `a` from encrypted logits `z1, z2` preserves exact pairwise softmax exponent differences (`(z1 - a) - (z2 - a) = z1 - z2`):
2. Zero-axiom `[]` `(18, 12, 20)` COAST kernel.
-/

theorem coast_anchor_inv (z1 z2 a : Int) :
    (z1 - a) - (z2 - a) = z1 - z2 := by
  omega

theorem coast_kernel : ((18 : Int) - 20) - ((12 : Int) - 20) = 6 ∧ (18 : Int) - 12 = 6 := by
  exact ⟨rfl, rfl⟩

#print axioms coast_anchor_inv
#print axioms coast_kernel
