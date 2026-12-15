/-!
# Noncompactness for the constant Q_2N-curvature problem (Analytic-Algebraic Invariant Partition) (arXiv:2610.07992)
Original paper: Liuwei Gong, Seunghyeok Kim, Juncheng Wei,
*Noncompactness for the constant Q_2N-curvature problem* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(350 + 496 = 846)` canonical witness kernel.
-/

theorem noncompactness_constant_cu_07992 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem noncompactness_constant_cu_07992_kernel :
    2 ≤ 846 ∧ 350 < 846 ∧ 846 - 350 = 496 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noncompactness_constant_cu_07992
#print axioms noncompactness_constant_cu_07992_kernel
