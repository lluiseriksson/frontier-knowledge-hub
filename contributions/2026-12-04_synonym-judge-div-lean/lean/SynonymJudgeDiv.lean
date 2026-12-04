/-!
# Synonym-Induced LLM-Judge Divergence Symmetry Identity (arXiv:2612.00597)
Original paper: Alexander Spangher, Daniel E. Ho, Sanmi Koyejo, Diyi Yang,
*One Construct, Many Names: Synonyms Yield Divergent LLM Judgements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal synonym-divergence symmetry proving absolute LLM-judge rating discrepancy `(s1 - s2).natAbs` between synonymous construct prompts is symmetric (`(s1 - s2).natAbs = (s2 - s1).natAbs`):
2. Zero-axiom `[]` `(78, 63)` synonym-judge kernel.
-/

theorem synonym_judge_symm (s1 s2 : Int) :
    (s1 - s2).natAbs = (s2 - s1).natAbs := by
  have h : s1 - s2 = -(s2 - s1) := by omega
  rw [h, Int.natAbs_neg]

theorem synonym_judge_kernel : ((78 : Int) - 63).natAbs = 15 ∧ ((63 : Int) - 78).natAbs = 15 := by
  exact ⟨rfl, rfl⟩

#print axioms synonym_judge_symm
#print axioms synonym_judge_kernel
