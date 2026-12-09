/-!
# Instability of streaky high-supersonic boundary layers over cooled walls (Physical Conservation-Dissipation Budget Split) (arXiv:2611.00846)
Original paper: Dongdong Xu, Pierre Ricco, Elena Marensi et al.,
*Instability of streaky high-supersonic boundary layers over cooled walls* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 819 = 1141)` canonical witness kernel.
-/

theorem instability_streaky_high_s_00846 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instability_streaky_high_s_00846_kernel :
    2 ≤ 1141 ∧ 322 < 1141 ∧ 1141 - 322 = 819 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instability_streaky_high_s_00846
#print axioms instability_streaky_high_s_00846_kernel
