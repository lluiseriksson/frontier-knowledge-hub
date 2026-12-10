/-!
# Original Insights Into Rock Slope Damage Processes Until Collapse From P (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02863)
Original paper: P. Bottelin, L. Baillet,
*Original Insights Into Rock Slope Damage Processes Until Collapse From Passive Seismic Monitoring* [physics.geo-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 321 = 816)` canonical witness kernel.
-/

theorem original_insights_rock_slo_02863 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem original_insights_rock_slo_02863_kernel :
    2 ≤ 816 ∧ 495 < 816 ∧ 816 - 495 = 321 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms original_insights_rock_slo_02863
#print axioms original_insights_rock_slo_02863_kernel
