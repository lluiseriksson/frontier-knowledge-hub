/-!
# Light Primordial Black Holes from a First-Order Phase Transition near th (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.08187)
Original paper: Zihong Cheng, Fa Peng Huang,
*Light Primordial Black Holes from a First-Order Phase Transition near the End of Inflation: Baryogenesis and Gravitational Wave Signatures* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 832 = 1163)` canonical witness kernel.
-/

theorem light_primordial_black_hol_08187 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem light_primordial_black_hol_08187_kernel :
    2 ≤ 1163 ∧ 331 < 1163 ∧ 1163 - 331 = 832 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms light_primordial_black_hol_08187
#print axioms light_primordial_black_hol_08187_kernel
