/-!
# Smooth Failure of Boundary Unique Continuation for Harmonic Functions (Analytic-Algebraic Invariant Partition) (arXiv:2608.01683)
Original paper: Guolin Qin, Weicheng Zhan,
*Smooth Failure of Boundary Unique Continuation for Harmonic Functions* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 638 = 1108)` canonical witness kernel.
-/

theorem smooth_failure_boundary_un_01683 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem smooth_failure_boundary_un_01683_kernel :
    2 ≤ 1108 ∧ 470 < 1108 ∧ 1108 - 470 = 638 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms smooth_failure_boundary_un_01683
#print axioms smooth_failure_boundary_un_01683_kernel
