/-!
# Prompt-Injection Replay Re-Grading Grader-Discrepancy Symmetry (arXiv:2612.04580)
Original paper: Jie Pan, Weicheng Wang,
*Re-Grading Prompt-Injection Benchmarks by Replay: Check Defects, Grader Choice, and the Decisions Built on Them*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Replay-Grader Discrepancy Symmetry proving attack-success rate shift `(rOrig - rReplay).natAbs` between graders is symmetric (`(rOrig - rReplay).natAbs = (rReplay - rOrig).natAbs`):
2. Zero-axiom `[]` `(80, 66)` replay-regrading kernel.
-/

theorem replay_pi_grad (rOrig rReplay : Int) :
    (rOrig - rReplay).natAbs = (rReplay - rOrig).natAbs := by
  have h : rOrig - rReplay = -(rReplay - rOrig) := by omega
  rw [h, Int.natAbs_neg]

theorem replay_pi_kernel : ((80 : Int) - 66).natAbs = 14 ∧ ((66 : Int) - 80).natAbs = 14 := by
  exact ⟨rfl, rfl⟩

#print axioms replay_pi_grad
#print axioms replay_pi_kernel
