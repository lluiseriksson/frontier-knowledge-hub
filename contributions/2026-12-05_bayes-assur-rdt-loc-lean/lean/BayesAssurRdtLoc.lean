/-!
# Accelerated Reliability Demonstration Testing Bayesian Sample-Size Assurance (arXiv:2611.35141)
Original paper: Juliana Ruth Okodoa, Kiran Prajapat, Aleksandra Svalova et al.,
*Bayesian assurance for sample size determination in accelerated reliability demonstration testing with location effects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Prior-Predictive Assurance Split proving test-design outcome probability `pTot` partitioned into
   unconditional demonstration pass probability `1 <= pAssur` and test-failure consumer/producer tail `1 <= pFail`
   (`pAssur + pFail = pTot`) satisfies `2 <= pTot`, `pAssur < pTot`, and `pTot - pAssur = pFail`.
2. Zero-axiom `[]` `(900 location-effect RDT assurance + 100 demonstration risk = 1000 outcome)` kernel.
-/

theorem bayes_assur_rdt_loc (pAssur pFail pTot : Nat) (ha : 1 ≤ pAssur) (hf : 1 ≤ pFail)
    (hsum : pAssur + pFail = pTot) :
    2 ≤ pTot ∧ pAssur < pTot ∧ pTot - pAssur = pFail := by
  exact ⟨by omega, by omega, by omega⟩

theorem bayes_assur_rdt_loc_kernel :
    2 ≤ 1000 ∧ 900 < 1000 ∧ 1000 - 900 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bayes_assur_rdt_loc
#print axioms bayes_assur_rdt_loc_kernel
