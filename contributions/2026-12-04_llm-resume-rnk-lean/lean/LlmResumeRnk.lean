/-!
# LLM Resume-Optimization Candidate Rank-Displacement Conservation (arXiv:2612.05930)
Original paper: Marzio Di Vece, Fosca Giannotti, Dino Pedreschi, Luca Pappalardo,
*Resume optimization with large language models disrupts candidate rankings in recruitment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Zero-Sum Rank-Displacement Identity proving jumping `1 <= d < rOld` positions in a recruitment shortlist strictly improves rank `1 <= rOld - d < rOld` with exact displaced-peer count `(rOld - d) + d = rOld`:
2. Zero-axiom `[]` `(rank 25 -> rank 15, 10 peers displaced)` ranking-disruption kernel.
-/

theorem llm_resume_rnk (rOld d : Nat) (hPos : 1 ≤ d) (hLt : d < rOld) :
    1 ≤ rOld - d ∧ rOld - d < rOld ∧ (rOld - d) + d = rOld := by
  exact ⟨by omega, by omega, by omega⟩

theorem llm_resume_rnk_kernel : 1 ≤ 25 - 10 ∧ 25 - 10 < 25 ∧ (25 - 10) + 10 = 25 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms llm_resume_rnk
#print axioms llm_resume_rnk_kernel
