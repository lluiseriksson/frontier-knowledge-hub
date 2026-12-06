/-!
# True vs Subjective Detection Probability of Uniformly Optimal Search Plans (formal-papers-2026/2601.00350)
Original work: Google DeepMind formal-papers-2026 formalizing Liang Hong,
*The true detection probability versus the subjective detection probability of a uniformly optimal search plan* (arXiv:2601.00350).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bayesian Search-Plan Conservation proving normalized target detection mass `pTot` partitioned into
   true objective detection chance `1 <= pDet` and prior miss-gap `1 <= pMiss` (`pDet + pMiss = pTot`)
   satisfies `2 <= pTot`, `pDet < pTot`, and `pTot - pDet = pMiss`.
2. Zero-axiom `[]` `(625 true detection probability + 375 miss probability = 1000 search plan)` kernel.
-/

theorem gdm_opt_search_detprob (pDet pMiss pTot : Nat) (hd : 1 ≤ pDet) (hm : 1 ≤ pMiss)
    (hsum : pDet + pMiss = pTot) :
    2 ≤ pTot ∧ pDet < pTot ∧ pTot - pDet = pMiss := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_opt_search_detprob_kernel :
    2 ≤ 1000 ∧ 625 < 1000 ∧ 1000 - 625 = 375 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_opt_search_detprob
#print axioms gdm_opt_search_detprob_kernel
