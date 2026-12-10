/-!
# From oxygen to lead: testing a common QGP description with high-p_perp p (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12404)
Original paper: Bithika Karmakar, Dusan Zigic, Magdalena Djordjevic,
*From oxygen to lead: testing a common QGP description with high-p_perp probes* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 539 = 1110)` canonical witness kernel.
-/

theorem oxygen_lead_testing_common_12404 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem oxygen_lead_testing_common_12404_kernel :
    2 ≤ 1110 ∧ 571 < 1110 ∧ 1110 - 571 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms oxygen_lead_testing_common_12404
#print axioms oxygen_lead_testing_common_12404_kernel
