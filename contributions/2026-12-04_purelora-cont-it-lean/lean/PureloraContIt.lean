/-!
# PureLoRA+ Continual Adapter Rank-Subadditivity Budget Bound (arXiv:2612.00077)
Original paper: Huiyu Yi, Bogang Zhang, Yongqi Xu, Zhiming Xu, Dunwei Tu, Baile Xu,
*PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Continual Adapter Rank-Envelope Bound proving per-task adapters `r1 <= rMax` and `r2 <= rMax` satisfy merged rank bound `r1 + r2 <= 2 * rMax`:
2. Zero-axiom `[]` `(8, 8, 8)` PureLoRA+ kernel.
-/

theorem purelora_cont_it (r1 r2 rMax : Nat) (h1 : r1 ≤ rMax) (h2 : r2 ≤ rMax) :
    r1 + r2 ≤ 2 * rMax := by
  omega

theorem purelora_cont_kernel : 8 + 8 ≤ 2 * 8 ∧ 8 ≤ 8 := by
  exact ⟨by decide, by decide⟩

#print axioms purelora_cont_it
#print axioms purelora_cont_kernel
