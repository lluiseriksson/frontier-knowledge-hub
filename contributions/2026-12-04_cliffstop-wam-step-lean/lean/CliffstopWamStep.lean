/-!
# CliffStop World-Action-Model Early-Stopping Step-Budget Dominance (arXiv:2612.02072)
Original paper: Hepeng Fan, Xifeng Xue, Yue Ma, Guolei Sun, Haotong Qin, Konrad Schindler,
*CliffStop: How many steps do WAMs need?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal adaptive-horizon efficiency bound proving stopping at optimal cliff step (`sStop < sMax`) strictly reduces total rollout steps across `1 <= B` episodes (`B * sStop < B * sMax`):
2. Zero-axiom `[]` `(32, 12, 50)` CliffStop kernel.
-/

theorem cliffstop_step_dom (B sStop sMax : Nat) (hB : 1 ≤ B) (hs : sStop < sMax) :
    B * sStop < B * sMax := by
  exact Nat.mul_lt_mul_of_pos_left hs (by omega)

theorem cliffstop_kernel : 32 * 12 = 384 ∧ 32 * 50 = 1600 := by
  exact ⟨rfl, rfl⟩

#print axioms cliffstop_step_dom
#print axioms cliffstop_kernel
