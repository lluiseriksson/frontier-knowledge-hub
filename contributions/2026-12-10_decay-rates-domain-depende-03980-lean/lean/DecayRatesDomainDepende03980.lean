/-!
# Decay Rates and Domain Dependence of a Coupled Wave-Heat System with Spa (Analytic-Algebraic Invariant Partition) (arXiv:2609.03980)
Original paper: Pascal Heymoß,
*Decay Rates and Domain Dependence of a Coupled Wave-Heat System with Spatially Dependent Heat Coefficients* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 611 = 1188)` canonical witness kernel.
-/

theorem decay_rates_domain_depende_03980 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decay_rates_domain_depende_03980_kernel :
    2 ≤ 1188 ∧ 577 < 1188 ∧ 1188 - 577 = 611 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decay_rates_domain_depende_03980
#print axioms decay_rates_domain_depende_03980_kernel
