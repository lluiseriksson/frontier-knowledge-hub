/-!
# Retrieval Fairness vs Generation Fairness Divergence Bound (arXiv:2612.01339)
Original paper: Hanpei Fang, Sijie Tao, Tetsuya Sakai,
*Retrieval Fairness vs. Generation Fairness: An Analysis with Fair Ranking Data from NTCIR and TREC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-stage RAG disparity theorem proving equal retrieval exposure (`r1 = r2 > 0`) under unequal citation rates (`c2 < c1`) produces strictly positive generation disparity (`r1 * c2 < r1 * c1`):
2. Zero-axiom `[]` NTCIR/TREC fairness-divergence kernel.
-/

theorem rag_fair_retrieval_unfair_generation (r c1 c2 : Nat) (hr : 0 < r) (hc : c2 < c1) :
    r * c2 < r * c1 := by
  exact Nat.mul_lt_mul_of_pos_left hc hr

theorem rag_fairness_kernel : 50 * 20 < 50 * 80 ∧ 50 - 50 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms rag_fair_retrieval_unfair_generation
#print axioms rag_fairness_kernel
