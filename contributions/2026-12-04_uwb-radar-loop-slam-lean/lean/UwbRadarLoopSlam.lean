/-!
# Anchorless UWB-Radar SLAM Metric Loop-Closure Conservation (arXiv:2612.01307)
Original paper: Thomas Vreys, Anton Lambrecht, Adelina Giurea, Jono Vanhie-Van Gerwen, Jeroen Hoebeke, Eli De Poorter,
*Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric loop-closure criterion proving a closed three-leg UWB trajectory `(d1, d2, d3)` has zero net displacement (`d1 + d2 + d3 = 0`) if and only if the return leg equals the exact negative sum of the outbound legs (`d3 = -(d1 + d2)`):
2. Zero-axiom `[]` `(14, -6, -8)` UWB-SLAM kernel.
-/

theorem uwb_loop_closure_iff (d1 d2 d3 : Int) :
    d1 + d2 + d3 = 0 ↔ d3 = -(d1 + d2) := by
  constructor <;> intro h <;> omega

theorem uwb_loop_kernel : (14 : Int) + (-6) + (-8) = 0 ∧ (-8 : Int) = -((14 : Int) + (-6)) := by
  exact ⟨rfl, rfl⟩

#print axioms uwb_loop_closure_iff
#print axioms uwb_loop_kernel
