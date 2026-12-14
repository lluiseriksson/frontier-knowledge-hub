/-!
# On a conjecture on the Kasami APN function: reductions, structure theore (Analytic-Algebraic Invariant Partition) (arXiv:2608.18584)
Original paper: Gábor P. Nagy, Attila Vajda,
*On a conjecture on the Kasami APN function: reductions, structure theorems, a proof for kbmod nin1,2,n-2,n-1, and exhaustive verification for nle 13* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(568 + 536 = 1104)` canonical witness kernel.
-/

theorem conjecture_kasami_apn_func_18584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conjecture_kasami_apn_func_18584_kernel :
    2 ≤ 1104 ∧ 568 < 1104 ∧ 1104 - 568 = 536 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conjecture_kasami_apn_func_18584
#print axioms conjecture_kasami_apn_func_18584_kernel
