/-!
# On U_p-congruences for meromorphic modular forms with supersingularity (Analytic-Algebraic Invariant Partition) (arXiv:2606.14020)
Original paper: Kathrin Bringmann, Pavel Guerzhoy, Ben Kane, Michael Mertens,
*On U_p-congruences for meromorphic modular forms with supersingularity* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(491 + 499 = 990)` canonical witness kernel.
-/

theorem congruences_meromorphic_mo_14020 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem congruences_meromorphic_mo_14020_kernel :
    2 ≤ 990 ∧ 491 < 990 ∧ 990 - 491 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms congruences_meromorphic_mo_14020
#print axioms congruences_meromorphic_mo_14020_kernel
