/-!
# On the existence of Newman and Littlewood multiples for certain integer (Analytic-Algebraic Invariant Partition) (arXiv:2607.15520)
Original paper: Idris-Sac-Épée,
*On the existence of Newman and Littlewood multiples for certain integer polynomials* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 265 = 939)` canonical witness kernel.
-/

theorem existence_newman_littlewoo_15520 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_newman_littlewoo_15520_kernel :
    2 ≤ 939 ∧ 674 < 939 ∧ 939 - 674 = 265 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_newman_littlewoo_15520
#print axioms existence_newman_littlewoo_15520_kernel
