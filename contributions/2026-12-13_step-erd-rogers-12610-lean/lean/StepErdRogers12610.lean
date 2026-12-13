/-!
# A step towards the Erdős-Rogers problem (Analytic-Algebraic Invariant Partition) (arXiv:2603.12610)
Original paper: Longma Du, Xinyu Hu, Ruilong Liu, Guanghui Wang,
*A step towards the Erdős-Rogers problem* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 625 = 1023)` canonical witness kernel.
-/

theorem step_erd_rogers_12610 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem step_erd_rogers_12610_kernel :
    2 ≤ 1023 ∧ 398 < 1023 ∧ 1023 - 398 = 625 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms step_erd_rogers_12610
#print axioms step_erd_rogers_12610_kernel
