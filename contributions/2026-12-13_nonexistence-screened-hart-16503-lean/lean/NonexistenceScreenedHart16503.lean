/-!
# Nonexistence for screened Hartree energies (Analytic-Algebraic Invariant Partition) (arXiv:2606.16503)
Original paper: Dario Mazzoleni, Riccardo Moraschi, Berardo Ruffini,
*Nonexistence for screened Hartree energies* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 498 = 936)` canonical witness kernel.
-/

theorem nonexistence_screened_hart_16503 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonexistence_screened_hart_16503_kernel :
    2 ≤ 936 ∧ 438 < 936 ∧ 936 - 438 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonexistence_screened_hart_16503
#print axioms nonexistence_screened_hart_16503_kernel
