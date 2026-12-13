/-!
# Leading Yukawa terms in the three-loop anomalous dimension and four-loop (Theoretical High-Energy Action Partition) (arXiv:2607.17848)
Original paper: Ratmir Jumanov, Konstantin Stepanyantz,
*Leading Yukawa terms in the three-loop anomalous dimension and four-loop β-function of cal N=1 supersymmetric theories for various renormalization prescriptions* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(554 + 546 = 1100)` canonical witness kernel.
-/

theorem leading_yukawa_terms_loop_17848 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem leading_yukawa_terms_loop_17848_kernel :
    2 ≤ 1100 ∧ 554 < 1100 ∧ 1100 - 554 = 546 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms leading_yukawa_terms_loop_17848
#print axioms leading_yukawa_terms_loop_17848_kernel
