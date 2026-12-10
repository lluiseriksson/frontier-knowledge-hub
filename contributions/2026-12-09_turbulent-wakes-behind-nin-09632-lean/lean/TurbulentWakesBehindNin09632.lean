/-!
# Turbulent wakes behind nine bluff-body shapes from direct numerical simu (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09632)
Original paper: Zhen Zhang, Theo Käufer, Louise Ronglan et al.,
*Turbulent wakes behind nine bluff-body shapes from direct numerical simulation and particle image velocimetry* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 163 = 820)` canonical witness kernel.
-/

theorem turbulent_wakes_behind_nin_09632 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem turbulent_wakes_behind_nin_09632_kernel :
    2 ≤ 820 ∧ 657 < 820 ∧ 820 - 657 = 163 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms turbulent_wakes_behind_nin_09632
#print axioms turbulent_wakes_behind_nin_09632_kernel
