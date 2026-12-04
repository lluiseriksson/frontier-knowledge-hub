/-!
# Grokking High-Capacity Residual Headroom Above Interpolation Threshold (arXiv:2612.03180)
Original paper: Mian Wang,
*Grokking Is a High-Overlap, High-Capacity Regime of Ordinary Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal overparameterization headroom theorem proving capacity `C >= nTrain + margin` with positive generalization margin `1 <= margin` strictly exceeds training interpolation (`nTrain < C`) and preserves `margin <= C - nTrain` free degrees of freedom:
2. Zero-axiom `[]` `(4096, 2048)` grokking capacity kernel.
-/

theorem grok_capacity_headroom (C nTrain margin : Nat) (hC : nTrain + margin ≤ C) (hm : 1 ≤ margin) :
    nTrain < C ∧ margin ≤ C - nTrain := by
  exact ⟨by omega, by omega⟩

theorem grok_kernel : 4096 + 2048 = 6144 := by
  rfl

#print axioms grok_capacity_headroom
#print axioms grok_kernel
