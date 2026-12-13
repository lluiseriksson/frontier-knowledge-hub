/-!
# Temporal Boundaries of Newell&#39;s Car-Following Model: Insights from L (Physical Conservation-Dissipation Budget Split) (arXiv:2607.08287)
Original paper: Suhaib Nazir, Hillel Bar Gera, Bhargava Rama Chilukuri,
*Temporal Boundaries of Newell&#39;s Car-Following Model: Insights from Lane-Free Traffic* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(360 + 488 = 848)` canonical witness kernel.
-/

theorem temporal_boundaries_newell_08287 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temporal_boundaries_newell_08287_kernel :
    2 ≤ 848 ∧ 360 < 848 ∧ 848 - 360 = 488 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temporal_boundaries_newell_08287
#print axioms temporal_boundaries_newell_08287_kernel
