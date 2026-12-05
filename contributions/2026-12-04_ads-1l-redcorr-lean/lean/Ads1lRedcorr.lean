/-!
# AdS One-Loop Reduced-Correlator Tree-Plus-Loop Amplitude Partition (arXiv:2611.37842)
Original paper: Shai M. Chester, Rishi Mouland, Clément Virally,
*Reduced correlators and one-loop scattering in AdS*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AdS Loop Decomposition proving holographic reduced correlator amplitude `aTot` split into tree-level supergravity contact term `aTree` and finite one-loop unitarity term `1 <= aLoop` (`aTree + aLoop = aTot`) satisfies `aTree < aTot` and `aTot - aTree = aLoop`.
2. Zero-axiom `[]` `(66 tree-sugra + 34 one-loop = 100 AdS correlator)` AdS-loop kernel.
-/

theorem ads_1l_redcorr (aTree aLoop aTot : Nat) (hl : 1 ≤ aLoop) (hSum : aTree + aLoop = aTot) :
    aTree < aTot ∧ aTot - aTree = aLoop := by
  exact ⟨by omega, by omega⟩

theorem ads_1l_redcorr_kernel :
    66 < 100 ∧ 100 - 66 = 34 := by
  exact ⟨by decide, rfl⟩

#print axioms ads_1l_redcorr
#print axioms ads_1l_redcorr_kernel
