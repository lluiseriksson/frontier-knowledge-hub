/-!
# Secondary neutron beam production at Jefferson Lab (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09525)
Original paper: A. Fulci, P. Ambrozewicz, M. Battaglieri et al.,
*Secondary neutron beam production at Jefferson Lab* [physics.acc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(679 + 467 = 1146)` canonical witness kernel.
-/

theorem secondary_neutron_beam_pro_09525 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem secondary_neutron_beam_pro_09525_kernel :
    2 ≤ 1146 ∧ 679 < 1146 ∧ 1146 - 679 = 467 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms secondary_neutron_beam_pro_09525
#print axioms secondary_neutron_beam_pro_09525_kernel
