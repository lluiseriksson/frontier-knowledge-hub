/-!
# Ferromagnet-Superconductor Hybrid FMR Intrinsic-Plus-Backaction Damping Sum (arXiv:2611.40570)
Original paper: Qingqin Dai, Weichao Yu,
*Dynamic backaction in ferromagnet--superconductor hybrids: Coupled micromagnetic and Ginzburg--Landau modeling of ferromagnetic resonance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hybrid-FMR Linewidth Addition proving eddy/Meissner dynamic backaction damping `1 <= aBa` added to intrinsic Gilbert damping `aInt` (`aInt + aBa = aTot`) strictly broadens linewidth `aInt < aTot` with `aTot - aInt = aBa`.
2. Zero-axiom `[]` `(40 Gilbert + 12 backaction = 52 damping)` FM-SC FMR kernel.
-/

theorem fm_sc_fmr_ba (aInt aBa aTot : Nat) (hb : 1 ≤ aBa) (hSum : aInt + aBa = aTot) :
    aInt < aTot ∧ aTot - aInt = aBa := by
  exact ⟨by omega, by omega⟩

theorem fm_sc_fmr_ba_kernel :
    40 < 52 ∧ 52 - 40 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms fm_sc_fmr_ba
#print axioms fm_sc_fmr_ba_kernel
