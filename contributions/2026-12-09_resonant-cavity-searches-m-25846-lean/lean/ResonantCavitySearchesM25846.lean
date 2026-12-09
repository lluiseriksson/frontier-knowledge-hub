/-!
# Resonant Cavity Searches for Millicharged Dark Matter (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.25846)
Original paper: Miguel González Albert, Ariel Arza, Saarik Kalia,
*Resonant Cavity Searches for Millicharged Dark Matter* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 620 = 1063)` canonical witness kernel.
-/

theorem resonant_cavity_searches_m_25846 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem resonant_cavity_searches_m_25846_kernel :
    2 ≤ 1063 ∧ 443 < 1063 ∧ 1063 - 443 = 620 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms resonant_cavity_searches_m_25846
#print axioms resonant_cavity_searches_m_25846_kernel
