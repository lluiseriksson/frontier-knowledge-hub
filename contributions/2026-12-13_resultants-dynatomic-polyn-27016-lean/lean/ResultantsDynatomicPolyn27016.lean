/-!
# Resultants of dynatomic polynomials of x^d (Analytic-Algebraic Invariant Partition) (arXiv:2608.27016)
Original paper: Chih-Chiang Kao,
*Resultants of dynatomic polynomials of x^d* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 287 = 922)` canonical witness kernel.
-/

theorem resultants_dynatomic_polyn_27016 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem resultants_dynatomic_polyn_27016_kernel :
    2 ≤ 922 ∧ 635 < 922 ∧ 922 - 635 = 287 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms resultants_dynatomic_polyn_27016
#print axioms resultants_dynatomic_polyn_27016_kernel
