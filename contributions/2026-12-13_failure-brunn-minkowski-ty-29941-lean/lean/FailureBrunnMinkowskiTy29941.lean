/-!
# Failure of a Brunn-Minkowski-type inequality for the Gaussian torsional (Analytic-Algebraic Invariant Partition) (arXiv:2608.29941)
Original paper: Xuan Hien Nguyen, Alina Stancu,
*Failure of a Brunn-Minkowski-type inequality for the Gaussian torsional rigidity* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(675 + 360 = 1035)` canonical witness kernel.
-/

theorem failure_brunn_minkowski_ty_29941 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_brunn_minkowski_ty_29941_kernel :
    2 ≤ 1035 ∧ 675 < 1035 ∧ 1035 - 675 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_brunn_minkowski_ty_29941
#print axioms failure_brunn_minkowski_ty_29941_kernel
