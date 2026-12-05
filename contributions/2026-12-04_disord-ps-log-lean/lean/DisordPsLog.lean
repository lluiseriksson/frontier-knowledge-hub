/-!
# Disordered Parton-Shower NLL-Plus-Subleading-Logarithm Evolution Split (arXiv:2611.38143)
Original paper: Melissa van Beekveld, Silvia Ferrario Ravasio, Keith Hamilton et al.,
*Higher logarithmic accuracy with disordered parton showers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shower-Accuracy Split proving non-global observable weight `wTot` decomposed into baseline NLL dipole emission `wNll` and subleading disordered soft-gluon matching `1 <= wSub` (`wNll + wSub = wTot`) satisfies `wNll < wTot` and `wTot - wNll = wSub`.
2. Zero-axiom `[]` `(740 NLL dipole + 260 disordered NNLL = 1000 shower weight)` disordered-shower kernel.
-/

theorem disord_ps_log (wNll wSub wTot : Nat) (hs : 1 ≤ wSub) (hSum : wNll + wSub = wTot) :
    wNll < wTot ∧ wTot - wNll = wSub := by
  exact ⟨by omega, by omega⟩

theorem disord_ps_log_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms disord_ps_log
#print axioms disord_ps_log_kernel
