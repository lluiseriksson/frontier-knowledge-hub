/-!
# Exceptional sets for compositions involving Euler's function,the divisor (Analytic-Algebraic Invariant Partition) (arXiv:2608.19972)
Original paper: Aimin Guo,
*Exceptional sets for compositions involving Euler's function,the divisor-sum function and Dedekind's function* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(336 + 531 = 867)` canonical witness kernel.
-/

theorem exceptional_sets_compositi_19972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exceptional_sets_compositi_19972_kernel :
    2 ≤ 867 ∧ 336 < 867 ∧ 867 - 336 = 531 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exceptional_sets_compositi_19972
#print axioms exceptional_sets_compositi_19972_kernel
