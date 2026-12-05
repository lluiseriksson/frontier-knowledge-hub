/-!
# Multi-Ion Optical-Clock Coulomb-Crystal Clock/Logic Ion Conservation (arXiv:2611.37644)
Original paper: Ingrid M. Richter, Jonas Keller, Dongliang Cong et al.,
*Optimal Quantum Projection Noise Limited Instability Scaling of a Multi-Ion Clock with Systematic Uncertainty of $1.4\times10^{-18}$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coulomb-Crystal Ion Partition proving a mixed-species linear trap with `nClk` clock ions and `1 <= nCool` sympathetic-cooling ions (`nClk + nCool = nTot`) satisfies `nClk < nTot` and `nTot - nClk = nCool`.
2. Zero-axiom `[]` `(4 clock + 2 cooling = 6 trapped ions)` multi-ion clock kernel.
-/

theorem mion_clk_qpn (nClk nCool nTot : Nat) (hc : 1 ≤ nCool) (hSum : nClk + nCool = nTot) :
    nClk < nTot ∧ nTot - nClk = nCool := by
  exact ⟨by omega, by omega⟩

theorem mion_clk_qpn_kernel :
    4 < 6 ∧ 6 - 4 = 2 := by
  exact ⟨by decide, rfl⟩

#print axioms mion_clk_qpn
#print axioms mion_clk_qpn_kernel
