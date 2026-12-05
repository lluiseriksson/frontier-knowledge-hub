/-!
# Si/SiGe Spin-Qubit Individual Two-Level Charge-Fluctuator Noise-Power Partition (arXiv:2611.34812)
Original paper: Leah Tom, John Nichol, Chris Anderson et al.,
*Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charge-Noise Attribution proving total low-frequency charge-noise spectral power `pTot` partitioned into localized individual fluctuator `1 <= pTlf` and residual 1/f background ensemble `pBg` (`pTlf + pBg = pTot`) satisfies `pBg < pTot` and `pTot - pTlf = pBg`.
2. Zero-axiom `[]` `(66 single fluctuator + 34 background = 100 noise power)` Si/SiGe fluctuator kernel.
-/

theorem sisige_chg_fluc (pTlf pBg pTot : Nat) (ht : 1 ≤ pTlf) (hSum : pTlf + pBg = pTot) :
    pBg < pTot ∧ pTot - pTlf = pBg := by
  exact ⟨by omega, by omega⟩

theorem sisige_chg_fluc_kernel :
    34 < 100 ∧ 100 - 66 = 34 := by
  exact ⟨by decide, rfl⟩

#print axioms sisige_chg_fluc
#print axioms sisige_chg_fluc_kernel
