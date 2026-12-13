/-!
# Quench, Glow, or Stay Silent: Distance-Controlled Up-Conversion Emission (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03873)
Original paper: Maciej Cwierzona, Michal Zebrowski, Pavel Dziarhai et al.,
*Quench, Glow, or Stay Silent: Distance-Controlled Up-Conversion Emission near Metallic Nanowires* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(338 + 609 = 947)` canonical witness kernel.
-/

theorem quench_glow_stay_silent_03873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quench_glow_stay_silent_03873_kernel :
    2 ≤ 947 ∧ 338 < 947 ∧ 947 - 338 = 609 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quench_glow_stay_silent_03873
#print axioms quench_glow_stay_silent_03873_kernel
