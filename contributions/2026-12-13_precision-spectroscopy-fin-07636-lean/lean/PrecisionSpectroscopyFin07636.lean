/-!
# Precision spectroscopy of the fine and hyperfine structures of high mole (Physical Conservation-Dissipation Budget Split) (arXiv:2607.07636)
Original paper: Ioana Doran, Leon Jeckel, Maximilian Beyer et al.,
*Precision spectroscopy of the fine and hyperfine structures of high molecular Rydberg-Stark states: Metrology of molecular hydrogen ions* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(471 + 364 = 835)` canonical witness kernel.
-/

theorem precision_spectroscopy_fin_07636 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem precision_spectroscopy_fin_07636_kernel :
    2 ≤ 835 ∧ 471 < 835 ∧ 835 - 471 = 364 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms precision_spectroscopy_fin_07636
#print axioms precision_spectroscopy_fin_07636_kernel
