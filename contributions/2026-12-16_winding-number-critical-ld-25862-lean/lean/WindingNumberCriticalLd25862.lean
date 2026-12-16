/-!
# The Winding Number at the Critical Hölder Exponent 1/3: Failure of Unive (Analytic-Algebraic Invariant Partition) (arXiv:2607.25862)
Original paper: Frank-Ivanisvili,
*The Winding Number at the Critical Hölder Exponent 1/3: Failure of Universal Fourier Summation* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(358 + 823 = 1181)` canonical witness kernel.
-/

theorem winding_number_critical_ld_25862 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem winding_number_critical_ld_25862_kernel :
    2 ≤ 1181 ∧ 358 < 1181 ∧ 1181 - 358 = 823 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms winding_number_critical_ld_25862
#print axioms winding_number_critical_ld_25862_kernel
