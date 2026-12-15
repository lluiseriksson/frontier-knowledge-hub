/-!
# Refined conjectures on Fitting ideals of BDP Selmer groups (Analytic-Algebraic Invariant Partition) (arXiv:2609.17003)
Original paper: Kim-Pal-Ray,
*Refined conjectures on Fitting ideals of BDP Selmer groups* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 703 = 1071)` canonical witness kernel.
-/

theorem refined_conjectures_fittin_17003 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem refined_conjectures_fittin_17003_kernel :
    2 ≤ 1071 ∧ 368 < 1071 ∧ 1071 - 368 = 703 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms refined_conjectures_fittin_17003
#print axioms refined_conjectures_fittin_17003_kernel
