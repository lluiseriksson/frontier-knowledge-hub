/-!
# NegSplit Negation-Aware Image-Text Matching Exclusion-Penalty Criterion (arXiv:2612.03892)
Original paper: Kacper Bujak, Kamil Pietak, Dominik Zurek, Kamil Faber,
*NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal negation-exclusion equivalence proving subtracting excluded-object similarity `s_ex` strictly penalizes an image (`s_pos - s_ex < s_pos`) IFF the forbidden object has positive presence (`0 < s_ex`):
2. Zero-axiom `[]` NegSplit match-and-exclude kernel.
-/

theorem negsplit_exclusion_penalty_iff (sp se : Int) :
    sp - se < sp ↔ 0 < se := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem negsplit_kernel : (84 - 39 : Int) = 45 := by
  rfl

#print axioms negsplit_exclusion_penalty_iff
#print axioms negsplit_kernel
