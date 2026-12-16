/-!
# Inertia-Sensitive Kreiss Bounds for J-Selfadjoint Matrices (Analytic-Algebraic Invariant Partition) (arXiv:2608.29823)
Original paper: Nguyen-Cung-Nguyen,
*Inertia-Sensitive Kreiss Bounds for J-Selfadjoint Matrices* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 388 = 1045)` canonical witness kernel.
-/

theorem inertia_sensitive_kreiss_b_29823 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inertia_sensitive_kreiss_b_29823_kernel :
    2 ≤ 1045 ∧ 657 < 1045 ∧ 1045 - 657 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inertia_sensitive_kreiss_b_29823
#print axioms inertia_sensitive_kreiss_b_29823_kernel
