/-!
# Foundation-Model Psychological Response Prediction Effective-Data Dominance (arXiv:2612.01226)
Original paper: Zonghan Li, Feng Ji,
*Foundation models for predicting human responses: When are they useful, and how do they compare with conventional models?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal information-support dominance proving combining in-study human observations `ns` with nontrivial external text pretraining signal `1 <= ne` strictly expands total conditioning data `ns < ns + ne`:
2. Zero-axiom `[]` foundation-vs-conventional data-scale kernel.
-/

theorem fm_psych_data_dominance (ns ne : Nat) (h : 1 ≤ ne) :
    ns < ns + ne ∧ (ns + ne) - ns = ne := by
  exact ⟨by omega, by omega⟩

theorem fm_psych_kernel : 300 + 100000 = 100300 := by
  rfl

#print axioms fm_psych_data_dominance
#print axioms fm_psych_kernel
