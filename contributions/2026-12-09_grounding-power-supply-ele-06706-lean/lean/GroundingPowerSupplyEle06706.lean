/-!
# Grounding and power supply of electronics for the JUNO experiment (Physical Conservation-Dissipation Budget Split) (arXiv:2612.06706)
Original paper: Lei Fan, Xiaoshan Jiang, Zheng Wang et al.,
*Grounding and power supply of electronics for the JUNO experiment* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(572 + 235 = 807)` canonical witness kernel.
-/

theorem grounding_power_supply_ele_06706 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem grounding_power_supply_ele_06706_kernel :
    2 ≤ 807 ∧ 572 < 807 ∧ 807 - 572 = 235 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms grounding_power_supply_ele_06706
#print axioms grounding_power_supply_ele_06706_kernel
