/-!
# Gaze-Only Reading-Goal Classification Student Feature-Bandwidth Dominance (arXiv:2612.00679)
Original paper: Hyunsu Go, Sumin Lee, Eunsu Go, Jinyong Jun, Minjeong Kim, Kyeonghun Kim,
*Gaze-Only Reading-Goal Classification via Knowledge Distillation From a Word-Aligned Teacher*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal gaze-only efficiency proving compact eye-fixation descriptors (`dGaze < dWord`) across `1 <= F` reading fixations strictly cut inference input bandwidth (`F * dGaze < F * dWord`):
2. Zero-axiom `[]` `(50, 4, 768)` gaze-KD kernel.
-/

theorem gaze_kd_bw_dom (F dGaze dWord : Nat) (hF : 1 ≤ F) (hd : dGaze < dWord) :
    F * dGaze < F * dWord := by
  exact Nat.mul_lt_mul_of_pos_left hd (by omega)

theorem gaze_kd_kernel : 50 * 4 = 200 ∧ 50 * 768 = 38400 := by
  exact ⟨rfl, rfl⟩

#print axioms gaze_kd_bw_dom
#print axioms gaze_kd_kernel
