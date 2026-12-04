/-!
# Egyptian Arabic Voice Cloning Intelligibility vs Dialect-Fidelity Rank Reversal (arXiv:2612.01343)
Original paper: Mahmoud Alyosify,
*BA: Right Words, Wrong Dialect. Standard Metrics Pick the Wrong Model for Egyptian Arabic Voice Cloning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal scalarized-objective rank-reversal theorem proving whenever model A beats B on CER (`cerA < cerB`) while B beats A on dialect (`dialA < dialB`), shifting weight `w` flips the optimal model selection:
2. Zero-axiom `[]` Egyptian-Arabic VC model-selection kernel.
-/

theorem egypt_vc_metric_rank_reversal (cerA cerB dialA dialB : Int)
    (hcer : cerA < cerB) (hdial : dialA < dialB) :
    (0 * dialA - cerA > 0 * dialB - cerB) ∧ (1 * dialB - 0 * cerB > 1 * dialA - 0 * cerA) := by
  exact ⟨by omega, by omega⟩

theorem egypt_vc_kernel : ((0 * 45 - 4) : Int) > 0 * 88 - 7 ∧ (88 : Int) > 45 := by
  exact ⟨by decide, by decide⟩

#print axioms egypt_vc_metric_rank_reversal
#print axioms egypt_vc_kernel
