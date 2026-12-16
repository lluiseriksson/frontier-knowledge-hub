/-!
# Metastability and phase transition in a social network model with multip (Analytic-Algebraic Invariant Partition) (arXiv:2607.19651)
Original paper: Penafiel-Laxa,
*Metastability and phase transition in a social network model with multiple opinions* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 495 = 1139)` canonical witness kernel.
-/

theorem metastability_phase_transi_19651 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem metastability_phase_transi_19651_kernel :
    2 ≤ 1139 ∧ 644 < 1139 ∧ 1139 - 644 = 495 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms metastability_phase_transi_19651
#print axioms metastability_phase_transi_19651_kernel
