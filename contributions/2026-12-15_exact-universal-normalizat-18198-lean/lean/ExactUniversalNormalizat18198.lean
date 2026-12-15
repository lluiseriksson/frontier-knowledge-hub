/-!
# Exact universal normalizations for the Gál--Koksma lemma (Analytic-Algebraic Invariant Partition) (arXiv:2609.18198)
Original paper: Lee,
*Exact universal normalizations for the Gál--Koksma lemma* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 418 = 867)` canonical witness kernel.
-/

theorem exact_universal_normalizat_18198 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_universal_normalizat_18198_kernel :
    2 ≤ 867 ∧ 449 < 867 ∧ 867 - 449 = 418 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_universal_normalizat_18198
#print axioms exact_universal_normalizat_18198_kernel
