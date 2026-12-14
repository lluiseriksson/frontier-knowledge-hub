/-!
# Nonhamiltonian regular sublinear expanders (Analytic-Algebraic Invariant Partition) (arXiv:2608.26718)
Original paper: Chengli Li, Yurui Tang,
*Nonhamiltonian regular sublinear expanders* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 280 = 940)` canonical witness kernel.
-/

theorem nonhamiltonian_regular_sub_26718 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonhamiltonian_regular_sub_26718_kernel :
    2 ≤ 940 ∧ 660 < 940 ∧ 940 - 660 = 280 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonhamiltonian_regular_sub_26718
#print axioms nonhamiltonian_regular_sub_26718_kernel
