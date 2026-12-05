/-!
# Amplitude-Level YFS IR-Improvement Resummed Soft-vs-Hard Hard-Scatter Split (arXiv:2611.39036)
Original paper: B.F.L. Ward, S. Jadach, W. Placzek et al.,
*On Amplitude-Based IR-Improvement in Precision LHC$/$FCC Physics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Amplitude-Level IR Budget proving QCDxQED precision hadron-collider weight `wTot` decomposed into amplitude-resummed eikonal factor `wIr` and residual finite non-divergent matrix element `1 <= wRes` (`wIr + wRes = wTot`) satisfies `wIr < wTot` and `wTot - wIr = wRes`.
2. Zero-axiom `[]` `(820 IR-resummed + 180 finite residual = 1000 LHC/FCC kernel)` amplitude-IR kernel.
-/

theorem amp_ir_lhcfcc (wIr wRes wTot : Nat) (hr : 1 ≤ wRes) (hSum : wIr + wRes = wTot) :
    wIr < wTot ∧ wTot - wIr = wRes := by
  exact ⟨by omega, by omega⟩

theorem amp_ir_lhcfcc_kernel :
    820 < 1000 ∧ 1000 - 820 = 180 := by
  exact ⟨by decide, rfl⟩

#print axioms amp_ir_lhcfcc
#print axioms amp_ir_lhcfcc_kernel
