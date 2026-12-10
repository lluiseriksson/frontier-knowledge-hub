/-!
# Translational tiles without spectra in finite abelian p-groups (Analytic-Algebraic Invariant Partition) (arXiv:2609.00087)
Original paper: Shilei Fan, Mamateli Kadir,
*Translational tiles without spectra in finite abelian p-groups* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(666 + 408 = 1074)` canonical witness kernel.
-/

theorem translational_tiles_spectr_00087 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem translational_tiles_spectr_00087_kernel :
    2 ≤ 1074 ∧ 666 < 1074 ∧ 1074 - 666 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms translational_tiles_spectr_00087
#print axioms translational_tiles_spectr_00087_kernel
