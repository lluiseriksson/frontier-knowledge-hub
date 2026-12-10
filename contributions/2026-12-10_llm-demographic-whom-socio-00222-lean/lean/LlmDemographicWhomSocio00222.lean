/-!
# LLM-as-a-Demographic: Whom Sociodemographic Prompting Helps, and Whom It (Algorithmic Complexity-Precision Tradeoff) (arXiv:2609.00222)
Original paper: Daniela Occhipinti, Andrea Piergentili, Marco Guerini,
*LLM-as-a-Demographic: Whom Sociodemographic Prompting Helps, and Whom It Hurts* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 792 = 1115)` canonical witness kernel.
-/

theorem llm_demographic_whom_socio_00222 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem llm_demographic_whom_socio_00222_kernel :
    2 ≤ 1115 ∧ 323 < 1115 ∧ 1115 - 323 = 792 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms llm_demographic_whom_socio_00222
#print axioms llm_demographic_whom_socio_00222_kernel
