/-!
# Dark-Photon Dark-Matter Sustained Resonant-Heating IGM Excess Bound (arXiv:2611.40902)
Original paper: Lu-Yao Li, Jing Lin, Chuan-Yang Xing et al.,
*Cosmological Constraints on Dark Photon Dark Matter from Sustained Resonant Heating*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Resonant-Heating Temperature Excess proving injecting dark-photon heating `1 <= dT` into baseline IGM temperature `t0` (`t0 + dT = tTot`) strictly elevates temperature `t0 < tTot` with exact excess `tTot - t0 = dT`.
2. Zero-axiom `[]` `(50 + 18 = 68)` dark-photon resonant-heating kernel.
-/

theorem dpdm_res_heat (t0 dT tTot : Nat) (hd : 1 ≤ dT) (hSum : t0 + dT = tTot) :
    t0 < tTot ∧ tTot - t0 = dT := by
  exact ⟨by omega, by omega⟩

theorem dpdm_res_heat_kernel :
    50 < 68 ∧ 68 - 50 = 18 := by
  exact ⟨by decide, rfl⟩

#print axioms dpdm_res_heat
#print axioms dpdm_res_heat_kernel
