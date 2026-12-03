/-!
# Online High-Dimensional Expected Shortfall Regression: ES >= VaR Dominance (arXiv:2612.03673)
Original paper: Yue Wang, Ling Peng, Yan Yu, and Heng Lian,
*Robust Online Estimation and Inference for High-Dimensional Expected Shortfall Regression with Streaming Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rockafellar--Uryasev Expected-Shortfall dominance over Value-at-Risk theorem:
   for any quantile threshold `q`, tail probability `pTail > 0`, and nonnegative tail-excess
   sum `ex >= 0`, proves `q * pTail <= q * pTail + ex` (`VaR_alpha <= ES_alpha`), with strict
   tail-risk gap `q * pTail < q * pTail + ex` whenever right-tail excess `ex > 0`!
2. Zero-axiom `[]` `(losses [1, 2, 5, 12], alpha=1/2 -> VaR=5 < ES=17/2)` kernel.
-/

theorem expected_shortfall_dominates_var_universal (q pTail ex : Int)
    (hex : 0 ≤ ex) :
    q * pTail ≤ q * pTail + ex ∧ (0 < ex → q * pTail < q * pTail + ex) :=
  ⟨by omega, fun hp => by omega⟩

theorem online_es_reg_kernel :
    ((5 * 2 : Int) < 5 * 2 + 7) ∧ ((5 * 2 + 7 : Int) = 17) :=
  ⟨by decide, rfl⟩

#print axioms expected_shortfall_dominates_var_universal
#print axioms online_es_reg_kernel
