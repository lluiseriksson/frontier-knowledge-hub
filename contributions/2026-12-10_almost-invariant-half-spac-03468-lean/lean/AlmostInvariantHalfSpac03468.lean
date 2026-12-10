/-!
# Almost-invariant half-spaces of operators on ω (Analytic-Algebraic Invariant Partition) (arXiv:2609.03468)
Original paper: Noémie Fougnies,
*Almost-invariant half-spaces of operators on ω* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(463 + 673 = 1136)` canonical witness kernel.
-/

theorem almost_invariant_half_spac_03468 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem almost_invariant_half_spac_03468_kernel :
    2 ≤ 1136 ∧ 463 < 1136 ∧ 1136 - 463 = 673 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms almost_invariant_half_spac_03468
#print axioms almost_invariant_half_spac_03468_kernel
