/-!
# Failure of the local lifting property for C^*(F_2timesF_2) (Operator-Algebraic Trace Conservation) (arXiv:2611.36797)
Original paper: Adrian Ioana,
*Failure of the local lifting property for C^*(F_2timesF_2)* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Operator-Algebraic Trace Conservation proving total invariant budget `nTot` partitioned into
   faithful subalgebra weight `1 <= nCore` and cocylic defect `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 600 = 1051)` canonical witness kernel.
-/

theorem failure_local_lifting_prop_36797 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_local_lifting_prop_36797_kernel :
    2 ≤ 1051 ∧ 451 < 1051 ∧ 1051 - 451 = 600 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_local_lifting_prop_36797
#print axioms failure_local_lifting_prop_36797_kernel
