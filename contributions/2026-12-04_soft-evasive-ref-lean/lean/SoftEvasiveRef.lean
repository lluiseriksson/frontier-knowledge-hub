/-!
# LLM Soft Evasive-Refusal Three-Way Response-Partition Conservation (arXiv:2612.02348)
Original paper: Jiaojiao Han, Sheldon Yu, Mingyu Jin, Wujiang Xu, Julian McAuley,
*Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal refusal-taxonomy partition proving direct answers, soft evasive refusals, and hard refusals (`nAns + nSoft + nHard = nTot`) bound each category (`nAns <= nTot ∧ nSoft <= nTot ∧ nHard <= nTot`):
2. Zero-axiom `[]` `(410, 325, 265, 1000)` soft-evasive kernel.
-/

theorem soft_evasive_tri_part (nAns nSoft nHard nTot : Nat) (h : nAns + nSoft + nHard = nTot) :
    nAns ≤ nTot ∧ nSoft ≤ nTot ∧ nHard ≤ nTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem soft_evasive_kernel : 410 + 325 + 265 = 1000 := by
  rfl

#print axioms soft_evasive_tri_part
#print axioms soft_evasive_kernel
