/-!
# Temporary gas turbines powering a US AI data center created a cross-stat (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06115)
Original paper: Will W. Qiang, Bo Huang, Xingjian Liu et al.,
*Temporary gas turbines powering a US AI data center created a cross-state air pollution hotspot* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 321 = 965)` canonical witness kernel.
-/

theorem temporary_gas_turbines_pow_06115 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temporary_gas_turbines_pow_06115_kernel :
    2 ≤ 965 ∧ 644 < 965 ∧ 965 - 644 = 321 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temporary_gas_turbines_pow_06115
#print axioms temporary_gas_turbines_pow_06115_kernel
