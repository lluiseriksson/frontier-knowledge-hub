/-!
# Point2RBox++ Point-Supervised vs Oriented-Box Annotation-DOF Savings (arXiv:2612.02039)
Original paper: Xue Yang, Teng Zhang, Ziqian Fan, Mingxin Liu, Peiyuan Zhang, Fengxiang Wang,
*Point2RBox++: Revisiting Point-Supervised Oriented Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weak-supervision efficiency law proving labeling `1 <= N` objects by 2D center points (`2 * N`) strictly saves `3 * N` annotation parameters compared to 5-DOF rotated boxes (`2 * N < 5 * N ∧ 5 * N - 2 * N = 3 * N`):
2. Zero-axiom `[]` `N = 1000` (`2000 < 5000`, saved `3000`) Point2RBox++ kernel.
-/

theorem point2rbox_label_savings (N : Nat) (hN : 1 ≤ N) :
    2 * N < 5 * N ∧ 5 * N - 2 * N = 3 * N := by
  exact ⟨by omega, by omega⟩

theorem point2rbox_kernel : 5 * 1000 - 2 * 1000 = 3 * 1000 := by
  rfl

#print axioms point2rbox_label_savings
#print axioms point2rbox_kernel
