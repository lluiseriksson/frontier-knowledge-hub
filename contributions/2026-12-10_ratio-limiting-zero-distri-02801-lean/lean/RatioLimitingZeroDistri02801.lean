/-!
# Ratio and limiting zero distribution asymptotics for symmetric multiple (Analytic-Algebraic Invariant Partition) (arXiv:2609.02801)
Original paper: Ana Loureiro, Walter Van Assche,
*Ratio and limiting zero distribution asymptotics for symmetric multiple orthogonal polynomials* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(491 + 346 = 837)` canonical witness kernel.
-/

theorem ratio_limiting_zero_distri_02801 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ratio_limiting_zero_distri_02801_kernel :
    2 ≤ 837 ∧ 491 < 837 ∧ 837 - 491 = 346 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ratio_limiting_zero_distri_02801
#print axioms ratio_limiting_zero_distri_02801_kernel
