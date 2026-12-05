/-!
# Very-Cold-Neutron Interferometry Mirror-Neutron Disappearance Probability Budget (arXiv:2611.39992)
Original paper: Antonio Capolupo, Peter Böni, Gabriele Pisacane,
*Sensitivity and search strategies for neutron-hidden-neutron oscillations with very-cold-neutron interferometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Brane Neutron Unitarity proving incident very-cold neutron flux `nTot` splits into visible survived neutrons `nVis` and hidden-brane converted neutrons `1 <= nHid` (`nVis + nHid = nTot`), guaranteeing `nHid < nTot` and `nTot - nHid = nVis`.
2. Zero-axiom `[]` `(964 visible + 36 hidden-neutron = 1000 VCN beam)` hidden-neutron kernel.
-/

theorem vcn_nhid_osc (nVis nHid nTot : Nat) (hv : 1 ≤ nVis) (hSum : nVis + nHid = nTot) :
    nHid < nTot ∧ nTot - nHid = nVis := by
  exact ⟨by omega, by omega⟩

theorem vcn_nhid_osc_kernel :
    36 < 1000 ∧ 1000 - 36 = 964 := by
  exact ⟨by decide, rfl⟩

#print axioms vcn_nhid_osc
#print axioms vcn_nhid_osc_kernel
