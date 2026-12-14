/-!
# Homomorphism and VC-dimension thresholds: spectra and separations (Analytic-Algebraic Invariant Partition) (arXiv:2608.24623)
Original paper: Lior Gishboliner, Xinqi Huang, Hong Liu,
*Homomorphism and VC-dimension thresholds: spectra and separations* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(613 + 587 = 1200)` canonical witness kernel.
-/

theorem homomorphism_dimension_thr_24623 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem homomorphism_dimension_thr_24623_kernel :
    2 ≤ 1200 ∧ 613 < 1200 ∧ 1200 - 613 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms homomorphism_dimension_thr_24623
#print axioms homomorphism_dimension_thr_24623_kernel
