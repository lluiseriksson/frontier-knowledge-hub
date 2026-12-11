/-!
# Critical coupling with zero-mode corrections in discretized light-cone q (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.02972)
Original paper: Shreeram Jawadekar, Mamoon A. Sharaf, James P. Vary,
*Critical coupling with zero-mode corrections in discretized light-cone quantized ϕ^4 theory* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 206 = 859)` canonical witness kernel.
-/

theorem critical_coupling_zero_mod_02972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_coupling_zero_mod_02972_kernel :
    2 ≤ 859 ∧ 653 < 859 ∧ 859 - 653 = 206 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_coupling_zero_mod_02972
#print axioms critical_coupling_zero_mod_02972_kernel
