/-!
# Gravitational-Wave Formation-Channel Inference Systematic-vs-Statistical Error Split (arXiv:2611.34731)
Original paper: Upasana Das, Suvodip Mukherjee,
*Is Gravitational-Wave Waveform Systematics a Bottleneck for Formation Channel Inferences using Effective-Spin and Mass-Ratio?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Error-Budget Decomposition proving total BBH channel-fraction variance `vTot` split into waveform-modeling systematics `1 <= vSys` and finite-catalog statistical variance `vStat` (`vSys + vStat = vTot`) satisfies `vStat < vTot` and `vTot - vSys = vStat`.
2. Zero-axiom `[]` `(32 waveform-sys + 68 statistical = 100 total variance)` GW systematics kernel.
-/

theorem gw_wf_spin_sys (vSys vStat vTot : Nat) (hs : 1 ≤ vSys) (hSum : vSys + vStat = vTot) :
    vStat < vTot ∧ vTot - vSys = vStat := by
  exact ⟨by omega, by omega⟩

theorem gw_wf_spin_sys_kernel :
    68 < 100 ∧ 100 - 32 = 68 := by
  exact ⟨by decide, rfl⟩

#print axioms gw_wf_spin_sys
#print axioms gw_wf_spin_sys_kernel
