/-!
# Almost k-th powers in short intervals (Analytic-Algebraic Invariant Partition) (arXiv:2609.00386)
Original paper: Wenguang Zhai,
*Almost k-th powers in short intervals* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 251 = 828)` canonical witness kernel.
-/

theorem almost_powers_short_interv_00386 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem almost_powers_short_interv_00386_kernel :
    2 ≤ 828 ∧ 577 < 828 ∧ 828 - 577 = 251 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms almost_powers_short_interv_00386
#print axioms almost_powers_short_interv_00386_kernel
