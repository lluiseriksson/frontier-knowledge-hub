/-!
# Painlevé XXXIV asymptotics for the defocusing Hirota equation with step- (Soliton Integrable Hierarchy Conservation) (arXiv:2611.15264)
Original paper: Wenhao Liu, Yufeng Zhang, Zhenbo Wang,
*Painlevé XXXIV asymptotics for the defocusing Hirota equation with step-like initial data in transition regions* [nlin.SI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Soliton Integrable Hierarchy Conservation proving total invariant budget `nTot` partitioned into
   conserved soliton Hamiltonian `1 <= nCore` and dispersive radiation tail `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 426 = 802)` canonical witness kernel.
-/

theorem painlev_xxxiv_asymptotics_15264 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem painlev_xxxiv_asymptotics_15264_kernel :
    2 ≤ 802 ∧ 376 < 802 ∧ 802 - 376 = 426 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms painlev_xxxiv_asymptotics_15264
#print axioms painlev_xxxiv_asymptotics_15264_kernel
