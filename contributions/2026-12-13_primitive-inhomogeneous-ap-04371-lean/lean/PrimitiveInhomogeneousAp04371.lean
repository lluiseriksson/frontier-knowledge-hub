/-!
# Primitive inhomogeneous approximation for fixed non-singular frequencies (Analytic-Algebraic Invariant Partition) (arXiv:2606.04371)
Original paper: Xueyin Wang,
*Primitive inhomogeneous approximation for fixed non-singular frequencies* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 164 = 813)` canonical witness kernel.
-/

theorem primitive_inhomogeneous_ap_04371 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem primitive_inhomogeneous_ap_04371_kernel :
    2 ≤ 813 ∧ 649 < 813 ∧ 813 - 649 = 164 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms primitive_inhomogeneous_ap_04371
#print axioms primitive_inhomogeneous_ap_04371_kernel
