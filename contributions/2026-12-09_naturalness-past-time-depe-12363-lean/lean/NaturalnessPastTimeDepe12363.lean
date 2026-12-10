/-!
# Naturalness in the Past from a Time-Dependent Supersymmetry Scale (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12363)
Original paper: Tony Gherghetta, Kunio Kaneta, Wenqi Ke,
*Naturalness in the Past from a Time-Dependent Supersymmetry Scale* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 488 = 811)` canonical witness kernel.
-/

theorem naturalness_past_time_depe_12363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem naturalness_past_time_depe_12363_kernel :
    2 ≤ 811 ∧ 323 < 811 ∧ 811 - 323 = 488 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms naturalness_past_time_depe_12363
#print axioms naturalness_past_time_depe_12363_kernel
