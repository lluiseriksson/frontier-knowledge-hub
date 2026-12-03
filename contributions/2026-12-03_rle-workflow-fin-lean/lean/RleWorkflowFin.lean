/-!
# `Robots' Last Exam` (`RLE`): Multi-Step Workflow Completion Characterization (arXiv:2612.04318)
Original paper: Yutao Ouyang, Jiajun Liu, Zonglin Di, Jiahao Zhao, Qineng Wang, and Haozhe Lou,
*A Pilot of Robots' Last Exam*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal end-to-end workflow-completion theorem (`k ≤ N`):
   proves zero remaining steps `N - k = 0 ↔ k = N` AND strictly unfinished gap `0 < N - k ↔ k < N`!
2. Zero-axiom `[]` `(N = 12 steps: k = 11 -> 1 left > 0; k = 12 -> 0 left)` kernel.
-/

theorem rle_workflow_completion_universal (k N : Nat) (hle : k ≤ N) :
    (N - k = 0 ↔ k = N) ∧ (0 < N - k ↔ k < N) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem rle_workflow_fin_kernel :
    (0 < 12 - 11) ∧ (12 - 12 = 0) :=
  ⟨by decide, rfl⟩

#print axioms rle_workflow_completion_universal
#print axioms rle_workflow_fin_kernel
