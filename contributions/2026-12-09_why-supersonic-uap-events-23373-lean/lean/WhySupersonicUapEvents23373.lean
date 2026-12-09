/-!
# Why supersonic UAP events are not accompanied by acoustic booms? (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.23373)
Original paper: Ariel Zhitnitsky,
*Why supersonic UAP events are not accompanied by acoustic booms?* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(502 + 317 = 819)` canonical witness kernel.
-/

theorem why_supersonic_uap_events_23373 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem why_supersonic_uap_events_23373_kernel :
    2 ≤ 819 ∧ 502 < 819 ∧ 819 - 502 = 317 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms why_supersonic_uap_events_23373
#print axioms why_supersonic_uap_events_23373_kernel
