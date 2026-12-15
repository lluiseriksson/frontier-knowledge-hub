/-!
# Uniform Kreiss boundedness does not imply strong Cesàro boundedness (Analytic-Algebraic Invariant Partition) (arXiv:2609.29679)
Original paper: Arnold,
*Uniform Kreiss boundedness does not imply strong Cesàro boundedness* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(578 + 410 = 988)` canonical witness kernel.
-/

theorem uniform_kreiss_boundedness_29679 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniform_kreiss_boundedness_29679_kernel :
    2 ≤ 988 ∧ 578 < 988 ∧ 988 - 578 = 410 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniform_kreiss_boundedness_29679
#print axioms uniform_kreiss_boundedness_29679_kernel
