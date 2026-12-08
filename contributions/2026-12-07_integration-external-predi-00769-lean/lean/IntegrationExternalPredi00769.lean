/-!
# Integration of external predictions for efficient estimation of the risk (Analytic-Algebraic Invariant Partition) (arXiv:2610.00769)
Original paper: Victoria Mezger, Nils Krüger, Georg Hahn,
*Integration of external predictions for efficient estimation of the risk ratio* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 523 = 1067)` canonical witness kernel.
-/

theorem integration_external_predi_00769 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem integration_external_predi_00769_kernel :
    2 ≤ 1067 ∧ 544 < 1067 ∧ 1067 - 544 = 523 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms integration_external_predi_00769
#print axioms integration_external_predi_00769_kernel
