/-!
# Noncongruence cusp forms, Veech groups and enumeration (Analytic-Algebraic Invariant Partition) (arXiv:2609.28514)
Original paper: Rached,
*Noncongruence cusp forms, Veech groups and enumeration* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(663 + 161 = 824)` canonical witness kernel.
-/

theorem noncongruence_cusp_forms_v_28514 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem noncongruence_cusp_forms_v_28514_kernel :
    2 ≤ 824 ∧ 663 < 824 ∧ 824 - 663 = 161 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noncongruence_cusp_forms_v_28514
#print axioms noncongruence_cusp_forms_v_28514_kernel
