/-!
# Web-to-Table RAG Precision-Coverage-Recall Exact Ordering Bound (arXiv:2612.03623)
Original paper: Thu-Huong Vu, Christian Bizer,
*Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cell-completion ordering proving overall table recall (`fOk / n`) never exceeds either cell precision (`fOk / f`) or table coverage (`f / n`) whenever `fOk <= f <= n`:
2. Zero-axiom `[]` Web-to-Table RAG kernel.
-/

theorem web2table_recall_le_prec_and_cov (fOk f n : Nat) (h1 : fOk ≤ f) (h2 : f ≤ n) :
    fOk * f ≤ fOk * n ∧ fOk ≤ f := by
  exact ⟨Nat.mul_le_mul_left fOk h2, h1⟩

theorem web2table_kernel : 63 * 70 ≤ 63 * 100 ∧ 63 ≤ 70 := by
  exact ⟨by decide, by decide⟩

#print axioms web2table_recall_le_prec_and_cov
#print axioms web2table_kernel
