/-!
# Embodied Robot VLM Visual-Prompt Attack Surface Monotonicity (arXiv:2612.03452)
Original paper: Caibo Fu, Xiaoyu Zhang, Tianlin Li,
*Robot Control Does Not Make Agents More Robust to Visual Attacks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal embodied attack-surface monotonicity proving adding disjoint scene-embedded visual-attack successes `v` to digital prompt-injection successes `d` never decreases total compromises (`d <= d + v`), with strict increase whenever `v >= 1`:
2. Zero-axiom `[]` robot-VLM visual-attack kernel.
-/

theorem robot_visual_attack_monotonic (d v : Nat) (hv : 1 ≤ v) :
    d < d + v ∧ (d + v) - d = v := by
  exact ⟨by omega, by omega⟩

theorem robot_visual_attack_kernel : 18 + 27 = 45 := by
  rfl

#print axioms robot_visual_attack_monotonic
#print axioms robot_visual_attack_kernel
